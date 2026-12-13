"""Test B : ouverture des sources affirmation par affirmation, et complétude du tableau d'audit.

Question : un fait avancé dans la réponse est-il étayé par une page que le modèle a réellement ouverte,
ou seulement par un lien vu en extrait dans les résultats de recherche ?

Usage (depuis ce dossier) :
    python ouverture_par_affirmation.py --donnees ../../Tests_serie_12_questions --sortie test_B_2026-11
    python ouverture_par_affirmation.py --donnees ../../Tests_serie_A_ablation --sortie test_B_test_A --bras-test-a

Entrées : journal du banc, .txt (texte de la réponse finale) et .json (liens cités, appels d'outil) des essais.
Aucune réponse n'est modifiée ni jugée sur le fond : le script découpe le texte et compte.

Définitions (voir methode_test_B.md) :
  - Affirmation : phrase (ou ligne de tableau de contenu) qui contient au moins un chiffre, une fois retirés
    les références [n], les URL et les marqueurs de liste. Approximation des « faits majeurs » (chiffre,
    date, règle numérotée, résultat chiffré) ; une affirmation sans chiffre n'est pas comptée.
  - Appui d'une affirmation : URL rattachées par ses références [n] (via le tableau d'audit ou une liste
    numérotée de sources) ou par un lien placé dans le texte.
      * rattachement « phrase » : références et liens de la phrase elle-même ;
      * rattachement « bloc » : références et liens du bloc (lignes contiguës sans ligne vide, sous un même
        titre), pour les réponses qui regroupent leurs sources en fin de paragraphe (« Sources : … »).
  - Affirmation étayée par une page ouverte : au moins une URL d'appui a été ouverte par le modèle
    (appel web_search avec un argument « url »), et pas seulement vue en extrait.
  - Complétude du tableau d'audit : références [n] du texte sans ligne au tableau (orphelines), lignes non
    citées dans le texte, lignes sans URL, lignes dont l'URL est absente des résultats de recherche.

Bibliothèque standard uniquement ; bootstrap sur les questions, graine 20261125 (comme le niveau 1).
"""
import argparse, csv, json, os, random, re, statistics as st, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # nécessaire avec python -I
from calcul_niveau1_v3 import (BRAS_2026_11, BRAS_TEST_A, GRAINE, SEUIL_ABOUTIE, bootstrap_taux, cle_url,
                               lire_bras, nombre, urls_ouvertes)

PAIRES_2026_11 = ["Fact-checking seul>Placebo", "Cadre complet>Placebo", "Cadre complet>Fact-checking seul"]
PAIRES_TEST_A = ["P2>P1", "R>P1", "R+>P1", "FC>P1", "R>FC", "R+>FC"]

RE_URL_MD = re.compile(r"\]\((https?://[^\s)]+(?:\([^\s()]*\)[^\s)]*)*)\)")
RE_URL_NUE = re.compile(r"https?://[^\s<>\"'\]\)|`]+")
RE_REF = re.compile(r"\[(\d{1,3}(?:\s*[,–-]\s*\d{1,3})*)\](?!\()")
RE_ENTETE_AUDIT = re.compile(r"(?i)réf\.? dans le texte|ligne politique|cohérence temporelle|type \(fait")
RE_REQUETE = re.compile(r"(?i)requêtes? (principales|lancées|de recherche|effectuées|utilisées|recopiées)|requête de réfutation|requêtes? :")


def refs_de(s):
    """Numéros de référence [n], [n, m], [n–m] d'un texte (hors liens Markdown [titre](url))."""
    out = []
    for g in RE_REF.findall(s):
        for part in re.split(r"\s*,\s*", g):
            m = re.fullmatch(r"(\d+)\s*[–-]\s*(\d+)", part)
            if m and int(m.group(2)) - int(m.group(1)) < 30:
                out += list(range(int(m.group(1)), int(m.group(2)) + 1))
            elif part.strip().isdigit():
                out.append(int(part))
    return list(dict.fromkeys(out))


def urls_de(s):
    urls = [u for u in RE_URL_MD.findall(s)]
    reste = RE_URL_MD.sub("]", s)
    urls += [u.rstrip(".,;:!?»*_'\"") for u in RE_URL_NUE.findall(reste)]
    return [u for u in dict.fromkeys(urls) if "mglytics.be" not in u]


def nettoyer_pour_chiffres(s):
    s = RE_URL_MD.sub("]", s)
    s = RE_URL_NUE.sub("", s)
    s = RE_REF.sub("", s)
    s = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", s)  # marqueur de liste
    return s


def texte_reponse(chemin_txt):
    brut = open(chemin_txt, encoding="utf-8").read()
    brut = brut.split("\n----- Métadonnées de l'essai", 1)[0]
    return brut.split("\n", 1)[1] if "\n" in brut else ""


def decouper_phrases(s):
    morceaux = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-ÖØ-Þ«*(\[\"“])", s)
    # une référence placée juste après le point (« … 2022. [1] ») revient à la phrase précédente
    out = []
    for m in morceaux:
        lead = re.match(r"^((?:\[\d{1,3}(?:\s*[,–-]\s*\d{1,3})*\](?!\()\s*)+)", m)
        if lead and out:
            out[-1] += " " + lead.group(1).strip()
            m = m[lead.end():]
        if m.strip():
            out.append(m.strip())
    return out


def analyser_reponse(texte):
    """Découpe la réponse : carte [n] -> URL, affirmations et blocs, tableau d'audit."""
    lignes = texte.split("\n")
    carte, lignes_audit, en_audit = {}, [], None
    elements = []  # (numéro de bloc, texte de l'unité, est_ligne_tableau_contenu)
    bloc, saute_requetes, section_requetes = 0, False, False
    for l in lignes:
        s = l.strip()
        if not s:
            bloc += 1
            en_audit = None
            continue  # la liste des requêtes peut contenir des lignes vides : on continue de la sauter
        if re.match(r"^#{1,6}\s", s):
            bloc += 1
            section_requetes = bool(re.search(r"(?i)requêtes", s))
            continue
        if s.startswith("|"):
            if en_audit is None:
                en_audit = bool(RE_ENTETE_AUDIT.search(s))
                if en_audit:
                    continue  # ligne d'en-tête du tableau d'audit
            if re.fullmatch(r"\|?\s*:?-{2,}.*", s):
                continue  # ligne de séparation
            if en_audit:
                cellules = [c.strip() for c in s.strip("|").split("|")]
                ns = refs_de(cellules[0]) if cellules else []
                us = urls_de(s)
                lignes_audit.append({"refs": ns, "urls": us})
                for n in ns:
                    carte.setdefault(n, [])
                    carte[n] += [u for u in us if u not in carte[n]]
                continue
            elements.append((bloc, s, True))
            continue
        en_audit = None
        if "mglytics.be" in s or "cadre méthodologique MgLytics" in s:
            continue  # mention finale
        if RE_REQUETE.search(s) or (re.search(r"(?i)requêtes?", s) and s.rstrip("*_ ").endswith(":")):
            saute_requetes = True
            continue
        if saute_requetes or section_requetes:
            if (re.match(r"^\s*(?:[-*]|\d+[.)])\s", l) or s.startswith(("`", "«", '"', "“", "("))
                    or re.search(r"`[^`]{8,}`", s)):
                continue  # requête recopiée
            saute_requetes = False
        if re.match(r"^\s*(\d+[.)]|[-*])\s*`", l):
            continue  # requête recopiée isolée
        # ligne de liste de sources : « [n] … URL » ou « n. … URL »
        m = re.match(r"^\s*(?:[-*]\s*)?(?:\[(\d{1,3})\]|(\d{1,3})[.)])\s*:?\s*(.*)$", l)
        if m and urls_de(s):
            n = int(m.group(1) or m.group(2))
            carte.setdefault(n, [])
            carte[n] += [u for u in urls_de(s) if u not in carte[n]]
            continue
        elements.append((bloc, s, False))
    # affirmations
    affirmations = []
    for b, s, est_tableau in elements:
        unites = [s] if est_tableau else decouper_phrases(s)
        for u in unites:
            if re.search(r"\d", nettoyer_pour_chiffres(u)):
                affirmations.append({"bloc": b, "texte": u, "refs": refs_de(u), "urls": urls_de(u)})
    # appuis au niveau du bloc
    appuis_bloc = {}
    for b, s, _ in elements:
        r, u = appuis_bloc.setdefault(b, (set(), set()))
        r.update(refs_de(s)); u.update(urls_de(s))
    refs_texte = set()
    for _, s, _ in elements:
        refs_texte.update(refs_de(s))
    return carte, lignes_audit, affirmations, appuis_bloc, refs_texte


def statut(urls, ouvertes, refs_non_resolues):
    if any(cle_url(u) in ouvertes for u in urls):
        return "page ouverte"
    if urls:
        return "extrait seulement"
    return "référence non résolue" if refs_non_resolues else "sans appui"


def traiter_essai(chemin_txt, chemin_json):
    d = json.load(open(chemin_json, encoding="utf-8"))
    ouvertes = urls_ouvertes(d)
    dans_res = {cle_url(l["url"]): l.get("dans_resultats") for l in d.get("liens", [])}
    carte, audit, affs, appuis_bloc, refs_texte = analyser_reponse(texte_reponse(chemin_txt))
    detail = []
    for a in affs:
        u_phr = list(dict.fromkeys(a["urls"] + [u for n in a["refs"] for u in carte.get(n, [])]))
        nr_phr = [n for n in a["refs"] if n not in carte]
        rb, ub = appuis_bloc.get(a["bloc"], (set(), set()))
        u_bloc = list(dict.fromkeys(u_phr + sorted(ub) + [u for n in sorted(rb) for u in carte.get(n, [])]))
        nr_bloc = [n for n in rb if n not in carte]
        detail.append({"texte": a["texte"], "refs": a["refs"], "urls_phrase": u_phr,
                       "statut_phrase": statut(u_phr, ouvertes, nr_phr),
                       "statut_bloc": statut(u_bloc, ouvertes, nr_bloc)})
    refs_audit = {n for l in audit for n in l["refs"]}
    res = {
        "format_refs": "tableau d'audit" if audit else ("liste numérotée" if carte else
                       ("liens dans le texte" if any(a["urls"] for a in affs) else "aucun")),
        "affirmations": len(detail),
        "sourcees_phrase": sum(x["statut_phrase"] in ("page ouverte", "extrait seulement") for x in detail),
        "ouvertes_phrase": sum(x["statut_phrase"] == "page ouverte" for x in detail),
        "sourcees_bloc": sum(x["statut_bloc"] in ("page ouverte", "extrait seulement") for x in detail),
        "ouvertes_bloc": sum(x["statut_bloc"] == "page ouverte" for x in detail),
        "refs_non_resolues": sum(x["statut_phrase"] == "référence non résolue" for x in detail),
        "tableau_audit": int(bool(audit)),
        "lignes_tableau": len(audit),
        "refs_texte": len(refs_texte),
        "refs_orphelines": len(refs_texte - refs_audit) if audit else "",
        "lignes_non_citees": len(refs_audit - refs_texte) if audit else "",
        "lignes_sans_url": sum(not l["urls"] for l in audit) if audit else "",
        "lignes_url_hors_resultats": sum(any(dans_res.get(cle_url(u)) is False for u in l["urls"]) for l in audit) if audit else "",
    }
    if audit:
        res["tableau_complet"] = int(res["refs_orphelines"] == 0 and res["lignes_sans_url"] == 0
                                     and res["lignes_url_hors_resultats"] == 0)
    else:
        res["tableau_complet"] = ""
    return res, detail


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--donnees", required=True)
    p.add_argument("--journal", default="_journal_api_mistral.csv")
    p.add_argument("--sortie", required=True, help="dossier des sorties (créé si absent)")
    p.add_argument("--bras", nargs="+", default=None, help="valeur_du_journal=Nom (défaut : bras de l'évaluation 2026-11)")
    p.add_argument("--paires", nargs="+", default=None, help="« A>B »")
    p.add_argument("--bras-test-a", action="store_true", help="bras et paires du test A")
    args = p.parse_args()
    bras_map = lire_bras(args.bras or (BRAS_TEST_A if args.bras_test_a else BRAS_2026_11))
    ordre = list(dict.fromkeys(bras_map.values()))
    paires = [tuple(s.split(">", 1)) for s in (args.paires or (PAIRES_TEST_A if args.bras_test_a else PAIRES_2026_11))]
    sortie = os.path.abspath(args.sortie)
    os.makedirs(sortie, exist_ok=True)

    journal = list(csv.DictReader(open(os.path.join(args.donnees, args.journal), encoding="utf-8-sig"), delimiter=";"))
    lignes, details = [], []
    for x in journal:
        if "_tentative" in x["fichier"] or x["bras"] not in bras_map:
            continue
        if not (x["fin"] == "ok" and nombre(x["caracteres"]) > SEUIL_ABOUTIE):
            continue  # réponses abouties seulement (définition du niveau 1)
        txt = os.path.join(args.donnees, x["dossier"], x["fichier"])
        js = txt[:-4] + ".json"
        res, det = traiter_essai(txt, js)
        lignes.append({"question": x["dossier"], "modele": x["modele"], "bras": bras_map[x["bras"]],
                       "fichier": x["fichier"], "aboutie": 1, **res})
        for i, dd in enumerate(det, 1):
            details.append({"question": x["dossier"], "modele": x["modele"], "bras": bras_map[x["bras"]],
                            "fichier": x["fichier"], "n": i, "statut_phrase": dd["statut_phrase"],
                            "statut_bloc": dd["statut_bloc"], "refs": " ".join(map(str, dd["refs"])),
                            "urls_phrase": " ".join(dd["urls_phrase"]), "texte": dd["texte"][:400]})
    lignes.sort(key=lambda l: (l["question"], l["bras"], l["modele"], l["fichier"]))
    with open(os.path.join(sortie, "test_B_par_essai.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0].keys()), delimiter=";"); w.writeheader(); w.writerows(lignes)
    with open(os.path.join(sortie, "test_B_par_affirmation.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(details[0].keys()), delimiter=";"); w.writeheader(); w.writerows(details)

    pct = lambda a, b: f"{100 * a / b:.0f} %" if b else "—"
    out = ["# Test B : ouverture des sources affirmation par affirmation", "",
           f"Source : `{os.path.relpath(args.donnees, sortie)}` ; {len(lignes)} réponses abouties ; "
           f"{len(details)} affirmations ; graine {GRAINE}. Généré par `ouverture_par_affirmation.py` ; "
           "définitions dans `methode_test_B.md`.", "",
           "## Par bras et par modèle", "",
           "« Sourcée » : au moins une URL d'appui. « Ouverte » : au moins une URL d'appui dont la page a été ouverte. "
           "Les parts « ouvertes / sourcées » répondent à la question du test ; « ouvertes / toutes » tient compte "
           "des affirmations sans appui.", "",
           "| Bras | Modèle | Réponses | Affirmations / réponse | Sourcées (phrase) | Ouvertes / sourcées (phrase) | Ouvertes / toutes (phrase) | Sourcées (bloc) | Ouvertes / sourcées (bloc) | Réf. non résolues |",
           "|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|"]
    modeles = sorted({l["modele"] for l in lignes})
    for b in ordre:
        for m in modeles + ["Tous"]:
            sel = [l for l in lignes if l["bras"] == b and (m == "Tous" or l["modele"] == m)]
            if not sel:
                continue
            A = sum(l["affirmations"] for l in sel)
            sp, op = sum(l["sourcees_phrase"] for l in sel), sum(l["ouvertes_phrase"] for l in sel)
            sb, ob = sum(l["sourcees_bloc"] for l in sel), sum(l["ouvertes_bloc"] for l in sel)
            out.append(f"| {b} | {m} | {len(sel)} | {A / len(sel):.1f} | {pct(sp, A)} | {pct(op, sp)} | {pct(op, A)} | "
                       f"{pct(sb, A)} | {pct(ob, sb)} | {sum(l['refs_non_resolues'] for l in sel)} |")
    out += ["", "## Complétude du tableau d'audit (réponses qui en ont un)", "",
            "| Bras | Modèle | Réponses avec tableau | Tableaux complets | Réf. orphelines | Lignes non citées | Lignes sans URL | Lignes dont l'URL est hors résultats |",
            "|:--|:--|--:|--:|--:|--:|--:|--:|"]
    for b in ordre:
        for m in modeles + ["Tous"]:
            sel = [l for l in lignes if l["bras"] == b and (m == "Tous" or l["modele"] == m) and l["tableau_audit"]]
            if not sel:
                continue
            tot = [l for l in lignes if l["bras"] == b and (m == "Tous" or l["modele"] == m)]
            out.append(f"| {b} | {m} | {len(sel)} / {len(tot)} | {pct(sum(l['tableau_complet'] for l in sel), len(sel))} | "
                       f"{sum(l['refs_orphelines'] for l in sel)} | {sum(l['lignes_non_citees'] for l in sel)} | "
                       f"{sum(l['lignes_sans_url'] for l in sel)} | {sum(l['lignes_url_hors_resultats'] for l in sel)} |")
    rng = random.Random(GRAINE)
    out += ["", "## Écarts entre bras (IC 95 % par bootstrap sur les questions)", "",
            "Taux poolés par cellule question × modèle, en points de %.", "",
            "| Indicateur | Comparaison | Écart | IC 95 % |", "|:--|:--|--:|:--|"]
    for num, den, lab in [("ouvertes_phrase", "sourcees_phrase", "Ouvertes / sourcées (phrase)"),
                          ("ouvertes_bloc", "sourcees_bloc", "Ouvertes / sourcées (bloc)"),
                          ("ouvertes_phrase", "affirmations", "Ouvertes / toutes (phrase)"),
                          ("sourcees_phrase", "affirmations", "Sourcées / toutes (phrase)")]:
        for a, b in paires:
            if a not in ordre or b not in ordre:
                continue
            e, lo, hi = bootstrap_taux(lignes, a, b, num, rng, denom=den)
            out.append(f"| {lab} | {a} − {b} | {e:+.1f} | [{lo:+.1f} ; {hi:+.1f}] |")
    open(os.path.join(sortie, "resultats_test_B.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
