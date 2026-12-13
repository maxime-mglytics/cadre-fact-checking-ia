"""Empreintes SHA-256 du test A : protocole, plan d'analyse, versions testées, textes envoyés, et données.

Usage (depuis ce dossier) :
    python empreintes.py                                         # au gel, avant la collecte
    python empreintes.py --donnees ../../Tests_serie_A_ablation  # après la collecte (données brutes ajoutées)

Écrit empreintes_sha256.txt. Le « texte envoyé » d'un cadre est le corps du SKILL.md sans en-tête YAML,
tel que le banc le place dans le prompt système (fonction lire_cadre du banc).
"""
import argparse, datetime as dt, hashlib, os, zipfile

ICI = os.path.dirname(os.path.abspath(__file__))
VERSIONS = os.path.join(ICI, "versions_testees")


def sha(octets):
    return hashlib.sha256(octets).hexdigest()


def corps_skill(chemin):
    if chemin.endswith(".zip"):
        with zipfile.ZipFile(chemin) as z:
            nom = sorted((n for n in z.namelist() if n.lower().endswith("skill.md")), key=len)[0]
            texte = z.read(nom).decode("utf-8-sig")
    else:
        texte = open(chemin, encoding="utf-8-sig").read()
    texte = texte.strip()
    if texte.startswith("---"):
        fin = texte.find("\n---", 3)
        if fin != -1:
            texte = texte[fin + 4:].strip()
    return texte


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--donnees", help="dossier des données brutes du test A")
    a = p.parse_args()
    out = [f"# Empreintes SHA-256 du test A, calculées le {dt.datetime.now().isoformat(timespec='seconds')}", ""]
    out += ["## Protocole et plan d'analyse"]
    for f in ("protocole.md", "plan_analyse.md"):
        out.append(f"{sha(open(os.path.join(ICI, f), 'rb').read())}  {f}")
    out += ["", "## Versions testées (fichiers)"]
    for f in sorted(os.listdir(VERSIONS)):
        out.append(f"{sha(open(os.path.join(VERSIONS, f), 'rb').read())}  versions_testees/{f}")
    out += ["", "## Textes envoyés (corps sans en-tête YAML, UTF-8)"]
    for f in sorted(os.listdir(VERSIONS)):
        if f.endswith((".zip",)) or (f.endswith(".md") and (f.startswith(("placebo", "cadre-")))):
            t = corps_skill(os.path.join(VERSIONS, f))
            out.append(f"{sha(t.encode('utf-8'))}  {f} ({len(t)} caractères)")
    if a.donnees:
        out += ["", f"## Données brutes ({os.path.relpath(a.donnees, ICI)})"]
        for racine, _, fichiers in sorted(os.walk(a.donnees)):
            for f in sorted(fichiers):
                c = os.path.join(racine, f)
                out.append(f"{sha(open(c, 'rb').read())}  {os.path.relpath(c, a.donnees).replace(os.sep, '/')}")
    open(os.path.join(ICI, "empreintes_sha256.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[:40]))


if __name__ == "__main__":
    main()
