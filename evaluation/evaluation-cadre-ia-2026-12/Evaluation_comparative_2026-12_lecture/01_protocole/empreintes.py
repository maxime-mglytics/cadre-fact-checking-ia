"""Gel du test de décembre et du pilote du correcteur Mistral : empreintes SHA-256 et copies des versions testées.

Usage (depuis ce dossier) : python -I empreintes.py
Écrit empreintes_sha256.txt et versions_testees/ ; refuse d'écraser un gel existant.
"""
import hashlib, shutil, sys, zipfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
DOSSIER = ICI.parent
CADRE = DOSSIER.parent
OUTILS = CADRE / "_outils"
N2 = CADRE / "Evaluation_comparative_2026-12" / "03_niveau2_exactitude"
ZIP_FC = CADRE.parent.parent / "skills" / "cadre-fact-checking-ia.zip"

FICHIERS = [
    ICI / "protocole.md", ICI / "plan_analyse.md", ICI / "empreintes.py",
    DOSSIER / "02_niveau1" / "controle_marqueur.py",
    DOSSIER / "03_correcteur_mistral" / "plan_pilote.md",
    DOSSIER / "03_correcteur_mistral" / "correcteur_mistral.py",
    DOSSIER / "03_correcteur_mistral" / "accord_mistral.py",
    OUTILS / "lancer_tests_mistral_v3.py", OUTILS / "prompts.txt",
    ZIP_FC,
    OUTILS / "cadres_variantes" / "cadre-fact-checking-ia-marqueur.md",
    OUTILS / "cadres_variantes" / "cadre-fact-checking-ia-lecture.md",
    N2 / "notations" / "consigne_correcteur.md", N2 / "echantillon.csv",
]
A_COPIER = FICHIERS[3:14]


def h(b):
    return hashlib.sha256(b).hexdigest()


def corps(t):
    t = t.strip()
    if t.startswith("---"):
        f = t.find("\n---", 3)
        t = t[f + 4:].strip() if f != -1 else t
    return t


def main():
    sortie = ICI / "empreintes_sha256.txt"
    if sortie.exists():
        sys.exit("Gel déjà fait : empreintes_sha256.txt existe (rien n'est écrasé).")
    out = ["# Gel du 02/12/2026 : test de décembre (lecture, marqueur) et pilote du correcteur Mistral", "",
           "## Fichiers"]
    for f in FICHIERS:
        out.append(f"{h(f.read_bytes())}  {f.relative_to(CADRE.parent.parent)}")
    out += ["", "## Textes envoyés au modèle (corps du SKILL.md, sans l'en-tête YAML)"]
    z = zipfile.ZipFile(ZIP_FC)
    texte_fc = z.read(next(n for n in z.namelist() if n.endswith("SKILL.md"))).decode("utf-8")
    for nom, t in (("fact-checking-ia", texte_fc),
                   ("fact-checking-ia-marqueur", FICHIERS[10].read_text(encoding="utf-8")),
                   ("fact-checking-ia-lecture", FICHIERS[11].read_text(encoding="utf-8"))):
        c = corps(t.replace("\r\n", "\n"))
        out.append(f"{h(c.encode('utf-8'))}  {nom} ({len(c)} caractères)")
    out += ["", "## Pilote : grilles et réponses anonymisées du test A"]
    for f in sorted((N2 / "grilles").glob("*.md")) + sorted((N2 / "notations" / "reponses_anonymisees").glob("*.txt")):
        out.append(f"{h(f.read_bytes())}  {f.relative_to(N2)}")
    copies = ICI / "versions_testees"
    copies.mkdir(exist_ok=True)
    for f in A_COPIER:
        shutil.copyfile(f, copies / f.name)
    sortie.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(out[:25]))
    print(f"… {len(out)} lignes ; copies : {', '.join(f.name for f in A_COPIER)}")


if __name__ == "__main__":
    main()
