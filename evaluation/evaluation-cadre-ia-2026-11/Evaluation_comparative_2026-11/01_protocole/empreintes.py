"""Empreintes SHA-256 des versions testées et des données brutes.

Usage (depuis ce dossier) :
    python empreintes.py --donnees ../../Tests_serie_12_questions --skills ../../../../skills

Sortie : empreintes_sha256.txt (une ligne « empreinte  chemin relatif »). Relancer le script
et comparer le fichier permet de vérifier qu'aucune donnée ni version n'a été modifiée.
"""
import argparse, hashlib, os


def sha(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 16), b""):
            h.update(bloc)
    return h.hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--donnees", required=True)
    p.add_argument("--skills", required=True, help="dossier des zips lus par le banc (MgLytics/skills)")
    a = p.parse_args()
    ici = os.path.dirname(os.path.abspath(__file__))
    lignes = ["# Versions testées (copies dans versions_testees/)"]
    for n in sorted(os.listdir(os.path.join(ici, "versions_testees"))):
        lignes.append(f"{sha(os.path.join(ici, 'versions_testees', n))}  versions_testees/{n}")
    lignes.append("# Zips lus par le banc pendant la série")
    for n in ("cadre-fact-checking-ia.zip", "sources-academiques.zip"):
        lignes.append(f"{sha(os.path.join(a.skills, n))}  skills/{n}")
    lignes.append("# Données brutes de la série (journal, réponses .txt, métadonnées .json)")
    for racine, _, fichiers in sorted(os.walk(a.donnees)):
        for n in sorted(fichiers):
            if n.endswith((".txt", ".json", ".csv")):
                chemin = os.path.join(racine, n)
                lignes.append(f"{sha(chemin)}  Tests_serie_12_questions/{os.path.relpath(chemin, a.donnees).replace(os.sep, '/')}")
    open(os.path.join(ici, "empreintes_sha256.txt"), "w", encoding="utf-8").write("\n".join(lignes) + "\n")
    print(len(lignes), "lignes")


if __name__ == "__main__":
    main()
