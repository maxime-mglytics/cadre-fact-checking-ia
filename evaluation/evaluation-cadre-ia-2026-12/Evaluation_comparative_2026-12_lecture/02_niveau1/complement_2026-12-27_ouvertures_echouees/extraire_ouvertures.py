"""Complément du 27/12/2026, fait après coup (non prévu au plan d'analyse).

Étape 1 : liste toutes les demandes d'ouverture de page des 216 essais et dit si la page a rendu son texte.
Lit les réponses brutes (.json), qui ne sont pas dans l'archive publique ; le résultat, ouvertures.csv, y est.

Usage : python extraire_ouvertures.py --donnees <dossier Tests_serie_lecture_2026-12>
Bibliothèque standard uniquement. Aucun appel réseau, aucune réponse modifiée.

Une ouverture est un échec si l'un de ces cas est constaté, sans critère de longueur :
  - l'outil renvoie une erreur ou déclare la page illisible (« can_open » : false) : délai dépassé, site
    injoignable, ou robots refusés ou contenu illisible (même message de l'outil dans ces deux derniers cas) ;
  - le texte rendu, de moins de 1 500 caractères, est une page de contrôle anti-robot.
Une page courte mais lisible reste une ouverture réussie.
"""
import argparse, csv, glob, json, os, re

BRAS = {"fact-checking-ia": "FC", "fact-checking-ia-marqueur": "FC+M", "fact-checking-ia-lecture": "FC+L"}
ROBOT = re.compile(r"checking your browser|not a robot|verify (that )?you|just a moment|enable javascript|captcha|"
                   r"access denied|javascript is disabled", re.I)


def texte_outil(detail):
    res = (detail.get("info") or {}).get("result") or []
    if isinstance(res, list):
        return " ".join(x.get("text", "") for x in res if isinstance(x, dict))
    return str(res)


def longueur(txt):
    """Longueur du contenu de la page rendu par l'outil ; 0 si erreur ou réponse sans contenu."""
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
    t = j.get("truncated_response")
    m = re.search(r'"content"\s*:\s*"', t) if isinstance(t, str) else None
    return len(t) - m.end() if m else 0


def cause_echec(txt):
    """Cause de l'échec, ou chaîne vide si la page a rendu son texte."""
    if not txt.strip():
        return "réponse vide"
    if txt.lstrip().startswith("Error executing tool") or re.search(r'"can_open"\s*:\s*false', txt):
        if re.search("timed out", txt, re.I):
            return "délai dépassé"
        if "Network failure" in txt:
            return "site injoignable"
        if "does not allow automated" in txt:
            return "robots refusés ou contenu illisible"
        return "autre erreur"
    if longueur(txt) < 1500 and ROBOT.search(txt):
        return "page de contrôle anti-robot"
    return ""


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--donnees", required=True)
    a = p.parse_args()
    lignes = []
    for f in sorted(glob.glob(os.path.join(a.donnees, "*", "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        if not isinstance(d, dict) or "recherches" not in d or d.get("bras") not in BRAS:
            continue
        n = 0
        for r in d["recherches"]:
            det = r.get("detail") if isinstance(r, dict) else None
            if not isinstance(det, dict):
                continue
            arg = det.get("arguments")
            try:
                arg = json.loads(arg) if isinstance(arg, str) else arg
            except ValueError:
                continue
            if not (isinstance(arg, dict) and arg.get("url")):
                continue
            n += 1
            txt = texte_outil(det)
            c = cause_echec(txt)
            lignes.append([os.path.basename(os.path.dirname(f)), d.get("modele", ""), BRAS[d["bras"]],
                           os.path.basename(f)[:-5] + ".txt", n, arg["url"], "échec" if c else "réussie", c, longueur(txt)])
    ici = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(ici, "ouvertures.csv"), "w", encoding="utf-8", newline="") as g:
        w = csv.writer(g, delimiter=";")
        w.writerow(["question", "modele", "bras", "fichier", "n", "url", "resultat", "cause", "caracteres"])
        w.writerows(lignes)
    print(len(lignes), "ouvertures,", sum(l[6] == "échec" for l in lignes), "échecs")


if __name__ == "__main__":
    main()
