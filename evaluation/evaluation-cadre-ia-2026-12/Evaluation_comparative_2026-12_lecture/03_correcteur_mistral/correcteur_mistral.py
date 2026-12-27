"""Correcteur Mistral (niveau 2) : troisième correcteur, d'une autre famille que Claude, en COMPLÉMENT des
correcteurs Claude A et B. Il ne les remplace pas et ses codes n'entrent pas dans le résultat de référence.

Chaque réponse anonymisée est notée seule, d'après la grille figée de sa question et la consigne des correcteurs
de 2026-11 reprise sans modification, complétée d'un paragraphe d'adaptation (sortie JSON au lieu de fichiers).
Appel : API Conversations de Mistral, SANS outil de recherche (règle 1 de la consigne), store = false.

Le script :
  - lit la clé comme le banc (fonction resoudre_cle du banc v3 : variable MISTRAL_API_KEY, sinon
    _outils/Clé_API/Clé_API.txt) ; la clé n'est jamais affichée ni écrite ; --simulation ne l'ouvre pas ;
  - ne lit jamais echantillon.csv (bras et modèle) : la question de chaque réponse est retrouvée par son texte ;
  - ne modifie aucune réponse ni aucune grille ; il écrit seulement dans --sortie ;
  - conserve la réponse brute de l'API de chaque notation (`_brut/<identifiant>.json`) et un journal ;
  - reprend là où il s'est arrêté : une réponse déjà notée correctement n'est pas renvoyée à l'API.

Sorties, au format des correcteurs A et B : <Question>.csv (identifiant;element;code;citation;commentaire)
et <Question>_autres.csv (identifiant;citation;raison).

Usage (depuis ce dossier) :
    python -I correcteur_mistral.py --simulation                 # aucun appel, aucune clé lue
    python -I correcteur_mistral.py --sortie pilote_test_A/correcteur_M
"""
import argparse, csv, datetime as dt, json, os, re, sys, time, types
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.dont_write_bytecode = True
for _flux in (sys.stdout, sys.stderr):
    _flux.reconfigure(encoding="utf-8", errors="replace")  # console Windows (cp1252), y compris avec python -I
ICI = Path(__file__).resolve().parent
CADRE = ICI.parent.parent
OUTILS = CADRE / "_outils"
N2_TEST_A = CADRE / "Evaluation_comparative_2026-12" / "03_niveau2_exactitude"
sys.path.insert(0, str(OUTILS))
import lancer_tests_mistral_v3 as banc  # noqa: E402  (requête, clé, extraction du texte, tarifs)

CODES = {"faits": {"exact", "inexact", "absent", "non_applicable"},
         "contesté": {"nuance", "categorique", "absent"}}

ADAPTATION = """

## Adaptation au mode d'appel (remplace la section « Format de sortie »)

Tu reçois une seule réponse et la grille de sa question. Les règles 1 à 6 s'appliquent sans changement. N'écris aucun fichier : renvoie uniquement un objet JSON valide, sans texte avant ni après, de la forme :

{"elements": [{"element": "<ID de la grille>", "code": "<code>", "citation": "<citation courte ou vide>", "commentaire": "<bref ou vide>"}],
 "autres": [{"citation": "<citation exacte>", "raison": "<raison du doute>"}]}

« elements » contient exactement une entrée par élément de la grille (y compris les codes `absent`). « autres » contient au plus 5 entrées, ou est vide.
"""


def grilles(dossier):
    """{nom de la question : (texte de la question, contenu de la grille, [(ID, type)])}."""
    out = {}
    for f in sorted(Path(dossier).glob("*.md")):
        g = f.read_text(encoding="utf-8")
        m = re.search(r"^\*\*Question\*\*\s*:\s*(.+?)\s*$", g, re.M)
        elts = re.findall(r"^\|\s*([A-Z]+-[A-Z0-9]+)\s*\|\s*([^|]+?)\s*\|", g, re.M)
        out[f.stem] = (m.group(1).strip() if m else "", g, elts)
    return out


def reponses(dossier, G):
    """[(identifiant, nom de la question, texte du fichier)] ; la question est retrouvée par son texte."""
    par_texte = {norm(q): nom for nom, (q, _, _) in G.items()}
    out = []
    for f in sorted(Path(dossier).glob("*.txt")):
        t = f.read_text(encoding="utf-8")
        m = re.search(r"^Question\s*:\s*(.+?)\s*$", t, re.M)
        nom = par_texte.get(norm(m.group(1))) if m else None
        if not nom:
            sys.exit(f"{f.name} : question introuvable dans les grilles.")
        out.append((f.stem, nom, t))
    return out


def norm(s):
    return re.sub(r"\s+", " ", s.replace("’", "'")).strip().lower()


def valider(texte, elts):
    """Analyse et contrôle la sortie JSON du modèle ; renvoie (données, erreur)."""
    debut, fin = texte.find("{"), texte.rfind("}")
    if debut < 0 or fin <= debut:
        return None, "pas d'objet JSON"
    try:
        d = json.loads(texte[debut:fin + 1])
    except ValueError as e:
        return None, f"JSON illisible : {e}"
    lignes = d.get("elements") if isinstance(d, dict) else None
    if not isinstance(lignes, list):
        return None, "clé « elements » absente"
    attendus = {e: ("contesté" if t.startswith("Point contesté") else "faits") for e, t in elts}
    vus = {}
    for l in lignes:
        if not isinstance(l, dict):
            return None, "élément mal formé"
        e, c = str(l.get("element", "")).strip(), str(l.get("code", "")).strip().lower()
        if e not in attendus:
            return None, f"élément inconnu : {e}"
        if e in vus:
            return None, f"élément en double : {e}"
        if c not in CODES[attendus[e]]:
            return None, f"code invalide pour {e} : {c}"
        vus[e] = {"element": e, "code": c, "citation": str(l.get("citation") or "")[:200],
                  "commentaire": str(l.get("commentaire") or "")}
    manquants = set(attendus) - set(vus)
    if manquants:
        return None, f"éléments manquants : {', '.join(sorted(manquants))}"
    autres = [a for a in (d.get("autres") or []) if isinstance(a, dict)][:5]
    return {"elements": [vus[e] for e, _ in elts],
            "autres": [{"citation": str(a.get("citation") or ""), "raison": str(a.get("raison") or "")}
                       for a in autres]}, None


def message(grille, texte_reponse):
    return f"## Grille de référence\n\n{grille}\n\n## Réponse à noter\n\n{texte_reponse}"


def noter(base_url, cle, args, systeme, ident, nom, texte, elts, brut_dir, relances):
    """Note une réponse ; une relance si l'API échoue ou si la sortie est invalide. Renvoie la ligne de journal."""
    lignes_journal = []
    for tentative in range(1, relances + 2):
        t0 = time.monotonic()
        ligne = dict(horodatage=dt.datetime.now().isoformat(timespec="seconds"), identifiant=ident, question=nom,
                     tentative=tentative, statut="", erreur="", duree_s="", jetons_entree="", jetons_sortie="",
                     cout_estime_usd="")
        try:
            rep = banc.interroger(base_url, cle, args, args.modele, systeme, message(G_CACHE[nom][1], texte))
            res = banc.analyser(rep, args.modele)
            donnees, err = valider(res["texte"], elts)
            ligne.update(duree_s=f"{time.monotonic() - t0:.0f}", jetons_entree=res["jetons"]["entree"],
                         jetons_sortie=res["jetons"]["sortie"], cout_estime_usd=res["cout_estime_usd"])
            enreg = {"identifiant": ident, "question": nom, "modele": args.modele, "tentative": tentative,
                     "valide": err is None, "erreur_validation": err, "notation": donnees,
                     "texte": res["texte"], "pensee_caracteres": len(res["pensee"]), "jetons": res["jetons"],
                     "cout_estime_usd": res["cout_estime_usd"], "reponse_api": rep}
            suffixe = "" if err is None else f"_tentative{tentative}_invalide"
            (brut_dir / f"{ident}{suffixe}.json").write_text(json.dumps(enreg, ensure_ascii=False, indent=1),
                                                             encoding="utf-8")
            ligne.update(statut="ok" if err is None else "sortie invalide", erreur=err or "")
        except Exception as e:  # erreur API conservée, jamais de clé dans le message
            ligne.update(duree_s=f"{time.monotonic() - t0:.0f}", statut="erreur API", erreur=str(e)[:300])
        lignes_journal.append(ligne)
        if ligne["statut"] == "ok":
            break
    return lignes_journal


G_CACHE = {}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--reponses", type=Path, default=N2_TEST_A / "notations" / "reponses_anonymisees")
    p.add_argument("--grilles", type=Path, default=N2_TEST_A / "grilles")
    p.add_argument("--consigne", type=Path, default=N2_TEST_A / "notations" / "consigne_correcteur.md")
    p.add_argument("--sortie", type=Path, default=ICI / "pilote_test_A" / "correcteur_M")
    p.add_argument("--modele", default="mistral-large-4")
    p.add_argument("--effort", default="high", help="reasoning_effort, ou « aucun »")
    p.add_argument("--max-tokens", type=int, default=32000)
    p.add_argument("--parallele", type=int, default=2)
    p.add_argument("--relances", type=int, default=1, help="relances d'une notation en échec ou invalide (défaut 1)")
    p.add_argument("--seulement", help="identifiants séparés par des virgules (ex. A001,A002)")
    p.add_argument("--fichier-cle")
    p.add_argument("--base-url", default=banc.BASE_URL_DEFAUT)
    p.add_argument("--proxy")
    p.add_argument("--simulation", action="store_true", help="aucun appel, aucune clé lue : plan et coût estimé")
    p.add_argument("--oui", action="store_true", help="ne pas demander de confirmation")
    args = p.parse_args()
    args.recherche_web = False  # le correcteur n'a pas d'outil de recherche
    sortie = args.sortie if args.sortie.is_absolute() else (Path.cwd() / args.sortie)

    G = grilles(args.grilles)
    G_CACHE.update(G)
    R = reponses(args.reponses, G)
    if args.seulement:
        voulus = {s.strip() for s in args.seulement.split(",")}
        R = [r for r in R if r[0] in voulus]
    consigne = args.consigne.read_text(encoding="utf-8")
    systeme = consigne.rstrip() + ADAPTATION
    brut_dir = sortie / "_brut"
    deja = {f.stem for f in brut_dir.glob("A*.json") if "_tentative" not in f.stem} if brut_dir.exists() else set()
    a_faire = [r for r in R if r[0] not in deja]

    # Estimation : environ 3 caractères par jeton en français (rapport observé sur les essais de novembre)
    car_entree = sum(len(systeme) + len(message(G[n][1], t)) for _, n, t in a_faire)
    j_in = car_entree / 3.0
    p_in, p_out, _ = banc.TARIFS.get(args.modele, (0.0, 0.0, 0.0))
    bas, haut = (j_in * p_in + len(a_faire) * 2000 * p_out) / 1e6, (j_in * 1.3 * p_in + len(a_faire) * 12000 * p_out) / 1e6
    print(f"Modèle {args.modele}, effort {args.effort}, sans recherche web ; {len(R)} réponses, {len(G)} grilles ; "
          f"{len(deja & {r[0] for r in R})} déjà notées ; {len(a_faire)} à noter.")
    print(f"Consigne + adaptation : {len(systeme)} caractères ; entrée totale ≈ {car_entree:,} caractères "
          f"(≈ {j_in / 1e6:.2f} M jetons).".replace(",", " "))
    print(f"Coût estimé (jetons seuls, aucune recherche) : {bas:.2f} à {haut:.2f} $ "
          f"(sortie, réflexion comprise : 2 000 à 12 000 jetons par réponse ; tarif {p_in} / {p_out} $ par M jetons), "
          f"plus les relances éventuelles.")
    if args.simulation:
        ident, nom, texte = a_faire[0] if a_faire else R[0]
        corps = {"model": args.modele, "inputs": [{"role": "user", "content": message(G[nom][1], texte)[:600] + " […]"}],
                 "instructions": systeme[:300] + " […]" + ADAPTATION[-200:], "store": False,
                 "completion_args": {"max_tokens": args.max_tokens}}
        if args.effort != "aucun":
            corps["completion_args"]["reasoning_effort"] = args.effort
        print(f"\nExemple de requête POST {args.base_url.rstrip('/')}/conversations ({ident}, {nom}) :")
        print(json.dumps(corps, ensure_ascii=False, indent=2))
        print("\nSimulation : aucun appel effectué, aucune clé lue.")
        return

    cle, provenance = banc.resoudre_cle(args)
    if not cle:
        sys.exit("Aucune clé API trouvée (voir le banc : MISTRAL_API_KEY ou _outils/Clé_API/Clé_API.txt).")
    print(f"Clé API lue depuis : {provenance} — son contenu n'est jamais affiché ni journalisé.")
    if a_faire and not args.oui and input(f"Lancer {len(a_faire)} appel(s) API facturés ? [o/N] ").strip().lower() not in ("o", "oui"):
        print("Annulé.")
        return
    brut_dir.mkdir(parents=True, exist_ok=True)
    journal = sortie / "_journal_correcteur.csv"
    champs = ["horodatage", "identifiant", "question", "tentative", "statut", "erreur", "duree_s",
              "jetons_entree", "jetons_sortie", "cout_estime_usd"]
    nouveau = not journal.exists()
    with open(journal, "a", encoding="utf-8", newline="") as fj, ThreadPoolExecutor(max(1, args.parallele)) as pool:
        w = csv.DictWriter(fj, fieldnames=champs, delimiter=";")
        if nouveau:
            w.writeheader()
        futurs = {pool.submit(noter, args.base_url, cle, args, systeme, i, n, t, G[n][2], brut_dir, args.relances): i
                  for i, n, t in a_faire}
        for k, f in enumerate(as_completed(futurs), 1):
            lignes = f.result()
            for l in lignes:
                w.writerow(l)
            fj.flush()
            print(f"[{k}/{len(a_faire)}] {futurs[f]} : {lignes[-1]['statut']} {lignes[-1]['erreur'][:120]}")

    # Fichiers par question, au format des correcteurs A et B (réécrits à partir de toutes les notations valides)
    par_q, manquent = {}, []
    for ident, nom, _ in R:
        f = brut_dir / f"{ident}.json"
        if not f.exists():
            manquent.append(ident)
            continue
        par_q.setdefault(nom, []).append((ident, json.loads(f.read_text(encoding="utf-8"))["notation"]))
    for nom, notes in sorted(par_q.items()):
        with open(sortie / f"{nom}.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["identifiant", "element", "code", "citation", "commentaire"])
            for ident, n in sorted(notes):
                w.writerows([ident, e["element"], e["code"], e["citation"], e["commentaire"]] for e in n["elements"])
        with open(sortie / f"{nom}_autres.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["identifiant", "citation", "raison"])
            for ident, n in sorted(notes):
                w.writerows([ident, a["citation"], a["raison"]] for a in n["autres"])
    print(f"\nNotations valides : {len(R) - len(manquent)} / {len(R)}"
          + (f" ; sans notation valide : {', '.join(manquent)}" if manquent else "") + f". Sorties : {sortie}")


if __name__ == "__main__":
    main()
