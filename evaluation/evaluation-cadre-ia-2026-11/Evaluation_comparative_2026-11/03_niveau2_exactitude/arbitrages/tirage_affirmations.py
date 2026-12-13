"""Tirage de l'échantillon des « autres affirmations douteuses » à vérifier à la source.

Usage (depuis ce dossier) :
    python tirage_affirmations.py

Règles (décision du 25/11/2026) :
  - population : tous les signalements des deux correcteurs (fichiers *_autres.csv), version 2 de
    l'anonymisation pour les 39 réponses concernées ;
  - fusion des doublons : deux signalements d'une même réponse dont les citations partagent leurs
    40 premiers caractères normalisés (ou dont l'une contient l'autre) forment une seule affirmation ;
  - tirage stratifié : 7 affirmations par question (graine 20261125), soit 84 au plus ;
  - le fichier de travail (affirmations_a_verifier.csv) ne contient pas le bras : la vérification
    se fait à l'aveugle. La correspondance avec le bras n'intervient qu'au calcul final.
Sorties : affirmations_population.csv (toutes, avec identifiant), affirmations_a_verifier.csv (échantillon).
"""
import csv, glob, os, random, re
from collections import defaultdict

ICI = os.path.dirname(os.path.abspath(__file__))
N = os.path.join(ICI, "..", "notations")
GRAINE, PAR_QUESTION = 20261125, 7


def norm(s):
    return re.sub(r"[^a-z0-9%€°]+", " ", s.lower().replace("*", "")).strip()


def main():
    modifiees = set(open(os.path.join(N, "reponses_modifiees_v2.txt"), encoding="utf-8").read().split())
    brut = []
    for c in "AB":
        for f in glob.glob(os.path.join(N, f"correcteur_{c}", "*_autres.csv")):
            q = os.path.basename(f)[:-len("_autres.csv")]
            for l in csv.DictReader(open(f, encoding="utf-8-sig"), delimiter=";"):
                if l["identifiant"].strip() not in modifiees:
                    brut.append((q, l["identifiant"].strip(), c, l.get("citation", ""), l.get("raison", "")))
        for f in glob.glob(os.path.join(N, f"correcteur_{c}_v2", "*_autres.csv")):
            q = os.path.basename(f)[:-len("_autres.csv")]
            for l in csv.DictReader(open(f, encoding="utf-8-sig"), delimiter=";"):
                brut.append((q, l["identifiant"].strip(), c, l.get("citation", ""), l.get("raison", "")))
    affirmations = []
    for q, i, c, cit, rai in sorted(brut):
        n = norm(cit)
        for a in affirmations:
            if a["identifiant"] == i and (a["_n"][:40] == n[:40] or n in a["_n"] or a["_n"] in n):
                a["signale_par"] += c if c not in a["signale_par"] else ""
                break
        else:
            affirmations.append(dict(question=q, identifiant=i, signale_par=c, citation=cit, raison=rai, _n=n))
    for k, a in enumerate(affirmations, 1):
        a["affirmation"] = f"AF{k:03d}"
    champs = ["affirmation", "question", "identifiant", "signale_par", "citation", "raison"]
    with open(os.path.join(ICI, "affirmations_population.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=champs, delimiter=";", extrasaction="ignore"); w.writeheader(); w.writerows(affirmations)
    rng = random.Random(GRAINE)
    par_q = defaultdict(list)
    for a in affirmations:
        par_q[a["question"]].append(a)
    tirees = []
    for q in sorted(par_q):
        tirees += rng.sample(par_q[q], min(PAR_QUESTION, len(par_q[q])))
    with open(os.path.join(ICI, "affirmations_a_verifier.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=champs + ["statut", "source", "commentaire"], delimiter=";", extrasaction="ignore")
        w.writeheader(); w.writerows(sorted(tirees, key=lambda a: a["affirmation"]))
    print(f"{len(brut)} signalements ; {len(affirmations)} affirmations après fusion ; {len(tirees)} tirées")


if __name__ == "__main__":
    main()
