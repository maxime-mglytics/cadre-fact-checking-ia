"""Tirage de l'échantillon du niveau 2 (exactitude).

Usage (depuis ce dossier) :
    python tirage_echantillon.py --essais ../02_niveau1_indicateurs_automatiques/donnees_par_essai.csv

Règle : pour chaque cellule question × bras × modèle, tirer au hasard 2 réponses parmi les
réponses abouties (graine fixe). Si moins de 2 réponses sont abouties, toutes sont prises et
la cellule est signalée « incomplète ». Chaque réponse reçoit un identifiant anonyme (R001…),
attribué dans un ordre aléatoire, pour la notation en aveugle.

Sortie : echantillon.csv (identifiant anonyme, fichier, question, bras, modèle, statut de la cellule).
La correspondance identifiant → bras n'est PAS transmise aux correcteurs.
"""
import argparse, csv, os, random

GRAINE = 20261125
PAR_CELLULE = 2


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--essais", required=True)
    args = p.parse_args()
    ici = os.path.dirname(os.path.abspath(__file__))
    lignes = list(csv.DictReader(open(args.essais, encoding="utf-8"), delimiter=";"))
    rng = random.Random(GRAINE)
    cellules = {}
    for l in lignes:
        cellules.setdefault((l["question"], l["bras"], l["modele"]), []).append(l)
    choix, incompletes = [], []
    for cle in sorted(cellules):
        abouties = sorted((l for l in cellules[cle] if l["aboutie"] == "1"), key=lambda l: l["fichier"])
        pris = rng.sample(abouties, min(PAR_CELLULE, len(abouties)))
        statut = "complète" if len(pris) == PAR_CELLULE else f"incomplète ({len(abouties)} aboutie(s) sur {len(cellules[cle])})"
        if statut != "complète":
            incompletes.append((*cle, statut))
        for l in sorted(pris, key=lambda l: l["fichier"]):
            choix.append(dict(fichier=l["fichier"], question=l["question"], bras=l["bras"], modele=l["modele"], cellule=statut))
    ordre = list(range(len(choix)))
    rng.shuffle(ordre)
    for rang, i in enumerate(ordre, 1):
        choix[i]["identifiant"] = f"R{rang:03d}"
    choix.sort(key=lambda c: c["identifiant"])
    with open(os.path.join(ici, "echantillon.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["identifiant", "question", "bras", "modele", "fichier", "cellule"], delimiter=";")
        w.writeheader(); w.writerows(choix)
    print(f"{len(choix)} réponses tirées ; {len(incompletes)} cellule(s) incomplète(s)")
    for x in incompletes:
        print("  ", *x)


if __name__ == "__main__":
    main()
