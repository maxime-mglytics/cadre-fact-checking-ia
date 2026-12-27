"""Empreintes SHA-256 du niveau 2 du test de décembre, calculées au gel (après validation du plan, avant toute notation).

Usage (depuis ce dossier) :  python -I empreintes_niveau2.py
Écrit empreintes_niveau2.txt : plan, scripts, consigne, grilles, échantillon et réponses anonymisées.
"""
import datetime as dt, glob, hashlib, os

ICI = os.path.dirname(os.path.abspath(__file__))
FICHIERS = ["plan_niveau2.md", "preparer_lecture.py", "calcul_niveau2_lecture.py", "empreintes_niveau2.py",
            "echantillon.csv", "controle_anonymisation.md", "notations/consigne_correcteur.md"]


def sha(chemin):
    return hashlib.sha256(open(chemin, "rb").read()).hexdigest()


def main():
    out = [f"# Gel du niveau 2 du test de décembre : {dt.datetime.now().isoformat(timespec='seconds')} (avant toute notation)", ""]
    for f in FICHIERS:
        out.append(f"{sha(os.path.join(ICI, f))}  {f}")
    for motif in ("grilles/*.md", "notations/reponses_anonymisees/*.txt"):
        for c in sorted(glob.glob(os.path.join(ICI, motif))):
            out.append(f"{sha(c)}  {os.path.relpath(c, ICI).replace(os.sep, '/')}")
    open(os.path.join(ICI, "empreintes_niveau2.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(f"{len(out) - 2} empreintes écrites")


if __name__ == "__main__":
    main()
