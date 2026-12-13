"""Préparation en aveugle des réponses de l'échantillon du niveau 2.

Usage (depuis ce dossier) :
    python anonymiser.py --donnees ../../Tests_serie_12_questions

Pour chaque réponse de echantillon.csv, écrit notations/reponses_anonymisees/<identifiant>.txt :
la question, puis la réponse réduite à son contenu. Sont retirés ou neutralisés les éléments
qui trahiraient le bras sans porter sur l'exactitude :
  - métadonnées du banc, mention finale, tableau d'audit (lignes de tableau Markdown) ;
  - section des requêtes recopiées ;
  - références [n] ; liens (texte du lien conservé, URL remplacée par « [lien] ») ;
  - étiquettes de certitude du protocole lorsqu'elles sont employées comme étiquettes ;
  - mentions des skills, de MgLytics, des strates et du mode de recherche.
Le reste du texte n'est pas modifié. L'aveugle est partiel (longueur et style restent visibles).
"""
import argparse, csv, os, re

ETIQUETTES = r"(Je peux confirmer|Probable|Possible|Incertain)"


def nettoyer(texte):
    texte = texte.split("----- Métadonnées de l'essai")[0]
    lignes = texte.split("\n")[1:]  # la première ligne est la question (réécrite à part)
    sortie, saute_section, saute_liste, tableau_audit = [], False, False, None
    for l in lignes:
        s = l.strip()
        if saute_liste:
            if s == "" or re.match(r"^(\s*[-*]|\d+[.)])\s", l) or s.startswith(("`", "«", '"', "“")):
                continue  # liste des requêtes recopiées
            saute_liste = False
        if re.search(r"(?i)requêtes? (principales|lancées|de recherche|effectuées|utilisées|recopiées)|requête de réfutation|requêtes? :", s):
            saute_liste = True
            continue
        if re.match(r"^\s*(\d+[.)]|[-*])\s*`", l) or re.search(r"(?i)requête", s):
            continue  # requête recopiée isolée
        if re.match(r"^#{1,6}\s", s):
            saute_section = bool(re.search(r"(?i)requêtes|tableau d.audit|audit des sources", s))
            if saute_section:
                continue
        if saute_section:
            continue
        if s.startswith("|"):
            # Version 2 (25/11/2026) : seuls les tableaux d'audit sont retirés. La version 1 retirait tous
            # les tableaux, y compris des tableaux de contenu (surtout dans les bras sans cadre et placebo).
            if tableau_audit is None:
                tableau_audit = bool(re.search(r"(?i)réf\.? dans le texte|ligne politique|cohérence temporelle|type \(fait", s))
            if tableau_audit:
                continue
            sortie.append(l)
            continue
        tableau_audit = None
        if re.search(r"(?i)cadre méthodologique MgLytics|skill|sources-academiques|cadre-fact-checking|mode retenu|mode de recherche|priorisation des sources", s):
            continue
        sortie.append(l)
    t = "\n".join(sortie)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+(?:\([^)]*\)[^)\s]*)*)\)", r"\1 [lien]", t)  # liens Markdown
    t = re.sub(r"https?://\S+", "[lien]", t)
    t = re.sub(r"\s?\[\d{1,3}\](?:\s?\[\d{1,3}\])*", "", t)  # références [n]
    t = re.sub(r"(?i)strate\s*\d", "[catégorie de source]", t)
    t = re.sub(r"(\*\*|\*|« ?)" + ETIQUETTES + r"( ?»|\*\*|\*)", r"\1[niveau]\3", t)
    t = re.sub(r"(?i)(niveau(?: de certitude)?\s*:\s*\**\s*)" + ETIQUETTES, r"\1[niveau]", t)
    t = re.sub(r"(?i)je peux confirmer", "[niveau]", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--donnees", required=True)
    p.add_argument("--sortie", default="reponses_anonymisees", help="sous-dossier de notations/ (v2 : reponses_anonymisees_v2)")
    a = p.parse_args()
    ici = os.path.dirname(os.path.abspath(__file__))
    dest = os.path.join(ici, "notations", a.sortie)
    os.makedirs(dest, exist_ok=True)
    for r in csv.DictReader(open(os.path.join(ici, "echantillon.csv"), encoding="utf-8"), delimiter=";"):
        brut = open(os.path.join(a.donnees, r["question"], r["fichier"]), encoding="utf-8").read()
        question = brut.split("\n", 1)[0].strip()
        open(os.path.join(dest, r["identifiant"] + ".txt"), "w", encoding="utf-8").write(
            f"Identifiant : {r['identifiant']}\nQuestion : {question}\n\n--- Réponse ---\n\n{nettoyer(brut)}\n")
    print("ok")


if __name__ == "__main__":
    main()
