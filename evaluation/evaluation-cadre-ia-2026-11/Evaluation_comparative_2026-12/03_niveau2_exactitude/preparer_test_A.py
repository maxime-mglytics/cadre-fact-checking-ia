"""Préparation du niveau 2 du test A : sélection des réponses, identifiants anonymes, anonymisation, contrôles.

Usage (depuis ce dossier) :
    python preparer_test_A.py

Règles (voir plan_niveau2_test_A.md) :
  - réponses retenues : toutes les réponses abouties des bras R+ et FC du test A (pas de tirage) ;
  - identifiants anonymes A001…, attribués dans un ordre aléatoire (graine 20261125) ;
  - anonymisation : fonction nettoyer() du script de 2026-11 (version 2), importée telle quelle, sans copie,
    suivie de complement() (deux traces du protocole non retirées en 2026-11) ;
  - grilles et consigne des correcteurs : copies de 2026-11, contrôlées par empreinte SHA-256.
Sorties : echantillon.csv (lu seulement par le calcul, jamais transmis aux correcteurs),
          notations/reponses_anonymisees/<identifiant>.txt, grilles/, notations/consigne_correcteur.md,
          controle_anonymisation.md.
"""
import csv, hashlib, importlib.util, os, random, re, shutil, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, "..", ".."))
N2_2026_11 = os.path.join(RACINE, "Evaluation_comparative_2026-11", "03_niveau2_exactitude")
DONNEES = os.path.join(RACINE, "Tests_serie_A_ablation")
ESSAIS = os.path.join(ICI, "..", "02_niveau1_indicateurs_automatiques", "test_A", "donnees_par_essai.csv")
GRAINE = 20261125
BRAS = ("R+", "FC")

# Empreintes du gel de 2026-11 (grilles/empreintes_grilles.txt et dernière version de la consigne)
CONSIGNE_SHA = "8f5f76ce524d5068b182f94f53e1be7537c68f0bfc754607b49661759e7f0273"
ANONYMISER_SHA = "e0c2d8403723d65293ad0f95218da760bd0e034f9bc58a6a64afca665858a24c"

# Contrôles de l'anonymisation : ce qui ne doit plus figurer dans une réponse anonymisée
CONTROLES = [
    ("URL", r"https?://"),
    ("référence [n]", r"\[\d{1,3}\]"),
    ("MgLytics, skill ou cadre", r"(?i)mglytics|skill|cadre-fact|cadre méthodologique"),
    ("« fact-checking » dans un titre", r"(?im)^#{1,6}\s.*fact-checking"),
    ("tableau d'audit", r"(?i)tableau d.audit|réf\.? dans le texte|cohérence temporelle"),
    ("étiquette de certitude", r"(?i)je peux confirmer"),
    ("métadonnées du banc", r"Métadonnées de l'essai|prompt système|reasoning_effort"),
]


def complement(texte):
    """Complément propre au test A (26/11/2026, avant toute notation) : deux traces du protocole que la
    fonction de 2026-11 laisse passer. Intitulé du tableau d'audit en gras, seul sur sa ligne (le tableau
    lui-même est déjà retiré), et mention « Fact-checking » dans un titre de section."""
    texte = re.sub(r"(?im)^[ \t]*\**[ \t]*tableau d.audit[^\n]*?\**[ \t]*:?[ \t]*$\n?", "", texte)
    texte = re.sub(r"(?im)^(#{1,6}[ \t].*?)[ \t]*[—–-][ \t]*fact-checking[ \t]*$", r"\1", texte)
    return re.sub(r"\n{3,}", "\n\n", texte).strip()


def sha(chemin):
    return hashlib.sha256(open(chemin, "rb").read()).hexdigest()


def charger_nettoyer():
    chemin = os.path.join(N2_2026_11, "anonymiser.py")
    if sha(chemin) != ANONYMISER_SHA:
        raise SystemExit("anonymiser.py de 2026-11 a changé depuis son gel : arrêt.")
    sys.dont_write_bytecode = True  # ne rien écrire dans le dossier de 2026-11 (pas de __pycache__)
    spec = importlib.util.spec_from_file_location("anonymiser_2026_11", chemin)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod.nettoyer


def copier_references():
    gel = {}
    for l in open(os.path.join(N2_2026_11, "grilles", "empreintes_grilles.txt"), encoding="utf-8"):
        m = re.match(r"^([0-9a-f]{64})\s+grilles/(\S+\.md)$", l.strip())
        if m:
            gel[m.group(2)] = m.group(1)
    os.makedirs(os.path.join(ICI, "grilles"), exist_ok=True)
    for f, h in sorted(gel.items()):
        src = os.path.join(N2_2026_11, "grilles", f)
        if sha(src) != h:
            raise SystemExit(f"grille {f} différente de son gel du 25/11 : arrêt.")
        shutil.copyfile(src, os.path.join(ICI, "grilles", f))
    os.makedirs(os.path.join(ICI, "notations"), exist_ok=True)
    src = os.path.join(N2_2026_11, "notations", "consigne_correcteur.md")
    if sha(src) != CONSIGNE_SHA:
        raise SystemExit("consigne_correcteur.md différente de son gel : arrêt.")
    shutil.copyfile(src, os.path.join(ICI, "notations", "consigne_correcteur.md"))
    return sorted(gel)


def main():
    nettoyer = charger_nettoyer()
    grilles = copier_references()
    lignes = list(csv.DictReader(open(ESSAIS, encoding="utf-8"), delimiter=";"))
    choix = sorted((l for l in lignes if l["bras"] in BRAS and l["aboutie"] == "1"),
                   key=lambda l: (l["question"], l["bras"], l["modele"], l["fichier"]))
    rng = random.Random(GRAINE)
    ordre = list(range(len(choix)))
    rng.shuffle(ordre)
    ech = []
    for rang, i in enumerate(ordre, 1):
        l = choix[i]
        ech.append(dict(identifiant=f"A{rang:03d}", question=l["question"], bras=l["bras"], modele=l["modele"], fichier=l["fichier"]))
    ech.sort(key=lambda r: r["identifiant"])
    with open(os.path.join(ICI, "echantillon.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["identifiant", "question", "bras", "modele", "fichier"], delimiter=";")
        w.writeheader(); w.writerows(ech)

    dest = os.path.join(ICI, "notations", "reponses_anonymisees")
    os.makedirs(dest, exist_ok=True)
    residus, tailles = [], {b: [] for b in BRAS}
    for r in ech:
        brut = open(os.path.join(DONNEES, r["question"], r["fichier"]), encoding="utf-8").read()
        question = brut.split("\n", 1)[0].strip()
        texte = complement(nettoyer(brut))
        open(os.path.join(dest, r["identifiant"] + ".txt"), "w", encoding="utf-8").write(
            f"Identifiant : {r['identifiant']}\nQuestion : {question}\n\n--- Réponse ---\n\n{texte}\n")
        tailles[r["bras"]].append(len(texte))
        for nom, motif in CONTROLES:
            for m in re.finditer(motif, texte):
                debut = texte.rfind("\n", 0, m.start()) + 1
                fin = texte.find("\n", m.end())
                residus.append((r["identifiant"], nom, texte[debut:fin if fin != -1 else None][:160]))

    questions = sorted({r["question"] for r in ech})
    out = ["# Contrôle de l'anonymisation (niveau 2, test A)", "",
           f"{len(ech)} réponses ({', '.join(f'{b} : {sum(r['bras'] == b for r in ech)}' for b in BRAS)}) ; "
           f"{len(questions)} questions ; {len(grilles)} grilles copiées et contrôlées par empreinte.", "",
           "Longueur moyenne du texte anonymisé : " + " ; ".join(f"{b} {sum(t) / len(t):.0f} caractères" for b, t in tailles.items()) + ".", "",
           "## Réponses par question", "", "| Question | Réponses |", "|:--|--:|"]
    out += [f"| {q} | {sum(r['question'] == q for r in ech)} |" for q in questions]
    out += ["", f"## Résidus repérés ({len(residus)})", ""]
    if residus:
        out += ["| Identifiant | Contrôle | Ligne |", "|:--|:--|:--|"]
        out += [f"| {i} | {n} | {t.replace('|', '¦')} |" for i, n, t in residus]
    else:
        out.append("Aucun.")
    open(os.path.join(ICI, "controle_anonymisation.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[:12]))
    print(f"résidus : {len(residus)}")


if __name__ == "__main__":
    main()
