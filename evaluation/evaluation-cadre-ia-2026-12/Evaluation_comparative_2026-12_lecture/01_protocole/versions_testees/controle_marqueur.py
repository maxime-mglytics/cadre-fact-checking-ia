"""Contrôle du marqueur « (extrait) » : la déclaration du modèle correspond-elle à ce qu'il a réellement fait ?

Pour chaque ligne du tableau d'audit qui porte une URL, le script compare :
  - ce que déclare la réponse : la ligne porte-t-elle le marqueur « (extrait) » ?
  - ce que montre le JSON de l'essai : la page de cette URL a-t-elle été ouverte (appel web_search avec un
    argument « url »), et l'ouverture a-t-elle renvoyé du contenu (au moins --seuil-contenu caractères) ?

Statut d'une ligne (plan d'analyse, § 3) :
  - « lue »               : page ouverte, contenu d'au moins --seuil-contenu caractères ;
  - « ouverture échouée » : ouverture demandée, mais erreur ou contenu plus court (page vide, JavaScript requis…) ;
  - « non ouverte »       : URL jamais ouverte (vue en extrait de recherche, ou hors résultats).
Une ligne « non lue » est « ouverture échouée » ou « non ouverte » : le marqueur y est attendu.

Indicateurs, par bras et modèle :
  - faux « lu » (principal) : part des lignes non lues SANS marqueur. C'est l'erreur qui compte : la réponse laisse
    croire que la page a été lue ;
  - faux « extrait » : part des lignes lues AVEC marqueur (erreur bénigne, par excès de prudence) ;
  - justesse : part des lignes où la déclaration est juste ;
  - réponses entièrement justes : réponses dont toutes les lignes non lues portent le marqueur.
IC 95 % du faux « lu » par bootstrap sur les questions (4 000 tirages, graine 20261125, comme le niveau 1).

Le script ne modifie aucune réponse ni aucun fichier de données : il lit, découpe et compte.
--simuler-marqueur ajoute le marqueur EN MÉMOIRE sur les lignes non lues (contrôle du script : faux « lu » = 0).

Usage (depuis ce dossier) :
    python -I controle_marqueur.py --donnees ../../Tests_serie_lecture_2026-12 --sortie resultats_marqueur
Essai à blanc sur le test A (aucun marqueur attendu) :
    python -I controle_marqueur.py --donnees ../../Tests_serie_A_ablation --sortie essai_test_A \
        --bras "avec:fact-checking-ia=FC" "avec:fact-checking-reduit-socle=R+"

Bibliothèque standard uniquement.
"""
import argparse, csv, json, os, random, re, sys
from collections import defaultdict

sys.dont_write_bytecode = True  # ne rien écrire dans les dossiers des scripts importés
for _flux in (sys.stdout, sys.stderr):
    _flux.reconfigure(encoding="utf-8", errors="replace")  # console Windows (cp1252), y compris avec python -I
ICI = os.path.dirname(os.path.abspath(__file__))
N1_TEST_A = os.path.normpath(os.path.join(ICI, "..", "..", "Evaluation_comparative_2026-12",
                                          "02_niveau1_indicateurs_automatiques"))
sys.path.insert(0, N1_TEST_A)
from calcul_niveau1_v3 import GRAINE, SEUIL_ABOUTIE, cle_url, lire_bras  # noqa: E402
from ouverture_par_affirmation import RE_ENTETE_AUDIT, texte_reponse, urls_de  # noqa: E402

BRAS_DEFAUT = ["avec:fact-checking-ia=FC", "avec:fact-checking-ia-marqueur=FC+M",
               "avec:fact-checking-ia-lecture=FC+L"]
RE_MARQUEUR = re.compile(r"\(\s*extraits?\s*\)", re.I)
TIRAGES = 4000


def longueur_contenu(detail):
    """Longueur du contenu renvoyé par une ouverture de page ; 0 si erreur ou contenu illisible."""
    res = (detail.get("info") or {}).get("result") or []
    if isinstance(res, list):
        txt = " ".join(x.get("text", "") for x in res if isinstance(x, dict))
    else:
        txt = str(res)
    if txt.lstrip().startswith("Error executing tool"):
        return 0
    try:
        j = json.loads(txt)
    except ValueError:
        return 0
    if not isinstance(j, dict):
        return 0
    if "content" in j:
        return len((j.get("content") or "").strip())
    tronque = j.get("truncated_response")
    if isinstance(tronque, str):  # réponse longue tronquée par l'API : le contenu commence après « "content":" »
        m = re.search(r'"content"\s*:\s*"', tronque)
        return len(tronque) - m.end() if m else 0
    return 0


def ouvertures(d):
    """{clé d'URL : plus long contenu obtenu} pour chaque page dont l'ouverture a été demandée."""
    out = {}
    for r in d.get("recherches", []):
        det = r.get("detail") if isinstance(r, dict) else None
        if not isinstance(det, dict):
            continue
        a = det.get("arguments")
        try:
            a = json.loads(a) if isinstance(a, str) else a
        except ValueError:
            a = {}
        if isinstance(a, dict) and a.get("url"):
            k = cle_url(a["url"])
            out[k] = max(out.get(k, 0), longueur_contenu(det))
    return out


def lignes_audit(texte):
    """Lignes de données du tableau d'audit (texte brut de la ligne), et marqueurs hors tableau."""
    lignes, hors_tableau, en_audit = [], 0, None
    for l in texte.split("\n"):
        s = l.strip()
        if not s.startswith("|"):
            en_audit = None
            hors_tableau += len(RE_MARQUEUR.findall(s))
            continue
        if en_audit is None:
            en_audit = bool(RE_ENTETE_AUDIT.search(s))
            if en_audit:
                continue  # en-tête
        if not en_audit:
            hors_tableau += len(RE_MARQUEUR.findall(s))
            continue
        if re.fullmatch(r"\|?\s*:?-{2,}.*", s):
            continue  # séparation
        lignes.append(s)
    return lignes, hors_tableau


def statut_ligne(urls, ouv, seuil):
    cles = [cle_url(u) for u in urls]
    if any(ouv.get(k, 0) >= seuil for k in cles):
        return "lue"
    if any(k in ouv for k in cles):
        return "ouverture échouée"
    return "non ouverte"


def charger(donnees, bras_map, seuil, simuler):
    journal = list(csv.DictReader(open(os.path.join(donnees, "_journal_api_mistral.csv"), encoding="utf-8-sig"),
                                  delimiter=";"))
    reponses, detail, ignores = [], [], defaultdict(int)
    for x in journal:
        if "_tentative" in x["fichier"] or x["bras"] not in bras_map:
            continue
        if x["fin"].startswith("erreur"):
            ignores["erreur API"] += 1
            continue
        base = os.path.join(donnees, x["dossier"], x["fichier"][:-4])
        texte = texte_reponse(base + ".txt")
        if len(texte) < SEUIL_ABOUTIE:
            ignores["non aboutie"] += 1
            continue
        ouv = ouvertures(json.load(open(base + ".json", encoding="utf-8")))
        lignes, hors = lignes_audit(texte)
        r = dict(question=x["dossier"], bras=bras_map[x["bras"]], modele=x["modele"], fichier=x["fichier"],
                 tableau=bool(lignes), hors_tableau=hors, lignes=[])
        for s in lignes:
            urls = urls_de(s)
            st_l = statut_ligne(urls, ouv, seuil) if urls else "sans URL"
            marque = bool(RE_MARQUEUR.search(s))
            if simuler and st_l in ("ouverture échouée", "non ouverte"):
                marque = True
            r["lignes"].append((st_l, marque))
            detail.append([x["dossier"], x["fichier"], r["bras"], x["modele"], urls[0] if urls else "", st_l,
                           int(marque)])
        reponses.append(r)
    return reponses, detail, ignores


def compter(reps):
    c = defaultdict(int)
    for r in reps:
        c["reponses"] += 1
        c["avec_tableau"] += r["tableau"]
        c["marqueurs_hors_tableau"] += r["hors_tableau"]
        non_lues_marquees = non_lues = 0
        for st_l, m in r["lignes"]:
            if st_l == "sans URL":
                c["sans_url"] += 1
                c["sans_url_marquees"] += m
                continue
            c["lignes_url"] += 1
            c[st_l] += 1
            if st_l == "lue":
                c["lues_marquees"] += m
            else:
                non_lues += 1
                non_lues_marquees += m
        c["non_lues"] += non_lues
        c["non_lues_marquees"] += non_lues_marquees
        if non_lues:
            c["reponses_avec_non_lues"] += 1
            c["reponses_entierement_justes"] += non_lues_marquees == non_lues
    return c


def pct(a, b):
    return f"{100 * a / b:.1f} %" if b else "—"


def ic_faux_lu(reps, rng):
    par_q = defaultdict(lambda: [0, 0])  # question -> [non lues sans marqueur, non lues]
    for r in reps:
        for st_l, m in r["lignes"]:
            if st_l in ("ouverture échouée", "non ouverte"):
                par_q[r["question"]][0] += not m
                par_q[r["question"]][1] += 1
    qs = sorted(par_q)
    if not qs or not sum(v[1] for v in par_q.values()):
        return None
    tir = []
    for _ in range(TIRAGES):
        e = [rng.choice(qs) for _ in qs]
        n = sum(par_q[q][1] for q in e)
        if n:
            tir.append(sum(par_q[q][0] for q in e) / n)
    tir.sort()
    return tir[int(.025 * len(tir))], tir[int(.975 * len(tir)) - 1]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--donnees", required=True, help="dossier de la collecte (journal du banc v3, .txt et .json)")
    p.add_argument("--sortie", required=True, help="dossier de sortie (créé ; ne doit pas déjà contenir de résultats)")
    p.add_argument("--bras", nargs="+", default=BRAS_DEFAUT, help="valeur_du_journal=Nom")
    p.add_argument("--seuil-contenu", type=int, default=500,
                   help="contenu minimal, en caractères, pour qu'une ouverture compte comme lecture (défaut 500)")
    p.add_argument("--simuler-marqueur", action="store_true",
                   help="contrôle du script : marque en mémoire toutes les lignes non lues")
    a = p.parse_args()
    sortie = os.path.join(ICI, a.sortie) if not os.path.isabs(a.sortie) else a.sortie
    if os.path.exists(os.path.join(sortie, "resultats_marqueur.md")):
        sys.exit(f"{sortie} contient déjà des résultats : choisir un autre --sortie (rien n'est écrasé).")
    bras_map = lire_bras(a.bras)
    reps, detail, ignores = charger(a.donnees, bras_map, a.seuil_contenu, a.simuler_marqueur)
    rng = random.Random(GRAINE)
    out = ["# Contrôle du marqueur « (extrait) »", "",
           f"Données : `{a.donnees}` ; seuil de contenu pour une lecture : {a.seuil_contenu} caractères ; "
           f"graine {GRAINE}, {TIRAGES} tirages. Généré par `controle_marqueur.py`."
           + (" **Marqueur simulé en mémoire (contrôle du script) : ces chiffres ne sont pas des résultats.**"
              if a.simuler_marqueur else ""), ""]
    if ignores:
        out += ["Réponses écartées : " + ", ".join(f"{k} {v}" for k, v in sorted(ignores.items())), ""]
    out += ["| Bras | Modèle | Réponses | Avec tableau | Lignes avec URL | Lues | Ouverture échouée | Non ouvertes "
            "| Faux « lu » [IC 95 %] | Faux « extrait » | Justesse | Réponses entièrement justes | Marqueurs hors tableau |",
            "|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|"]
    groupes = defaultdict(list)
    for r in reps:
        groupes[(r["bras"], r["modele"])].append(r)
        groupes[(r["bras"], "les deux")].append(r)
    ordre = {nom: i for i, nom in enumerate(bras_map.values())}
    for (b, m) in sorted(groupes, key=lambda k: (ordre.get(k[0], 99), k[1] == "les deux", k[1])):
        sel = groupes[(b, m)]
        c = compter(sel)
        ic = ic_faux_lu(sel, rng)
        faux_lu = pct(c["non_lues"] - c["non_lues_marquees"], c["non_lues"])
        if ic:
            faux_lu += f" [{100 * ic[0]:.1f} ; {100 * ic[1]:.1f}]"
        justes = (c["lue"] - c["lues_marquees"]) + c["non_lues_marquees"]
        out.append(f"| {b} | {m} | {c['reponses']} | {c['avec_tableau']} | {c['lignes_url']} | {pct(c['lue'], c['lignes_url'])} "
                   f"| {pct(c['ouverture échouée'], c['lignes_url'])} | {pct(c['non ouverte'], c['lignes_url'])} | {faux_lu} "
                   f"| {pct(c['lues_marquees'], c['lue'])} | {pct(justes, c['lignes_url'])} "
                   f"| {c['reponses_entierement_justes']} / {c['reponses_avec_non_lues']} | {c['marqueurs_hors_tableau']} |")
    out += ["", "Faux « lu » : part des lignes non lues (ouverture échouée ou non ouverte) sans le marqueur. "
            "Faux « extrait » : part des lignes lues qui portent le marqueur. "
            "Les lignes sans URL (« lien non disponible ») ne sont pas comptées."]
    os.makedirs(sortie, exist_ok=True)
    with open(os.path.join(sortie, "detail_lignes.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["question", "fichier", "bras", "modele", "premiere_url", "statut", "marqueur"])
        w.writerows(detail)
    with open(os.path.join(sortie, "resultats_marqueur.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
