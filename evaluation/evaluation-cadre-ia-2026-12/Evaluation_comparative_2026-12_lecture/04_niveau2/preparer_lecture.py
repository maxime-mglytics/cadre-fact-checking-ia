"""Préparation du niveau 2 du test de décembre : sélection des réponses, identifiants anonymes, anonymisation, contrôles.

Usage (depuis ce dossier) :
    python -I preparer_lecture.py

Règles (voir plan_niveau2_PROJET.md, puis plan figé) :
  - réponses retenues : toutes les réponses abouties des bras FC et FC+L (pas de tirage ; FC+M n'est pas noté) ;
  - identifiants anonymes L001…, attribués dans un ordre aléatoire (graine 20261125) ;
  - anonymisation : nettoyer() de 2026-11 (version 2) et complement() du test A, importés sans copie et contrôlés
    par empreinte, puis retrait_marqueur() (nouveau) : toute parenthèse qui commence par « extrait » ;
  - grilles : copies des grilles de 2026-11, contrôlées par empreinte ; la consigne des correcteurs est écrite à part
    (consigne du test A, contrôlée par empreinte, complétée des précisions décidées les 12 et 13/12/2026).
N'écrit que dans ce dossier. Sorties : echantillon.csv (lu seulement par le calcul, jamais transmis aux correcteurs),
notations/reponses_anonymisees/<identifiant>.txt, grilles/, controle_anonymisation.md.
"""
import csv, hashlib, importlib.util, os, random, re, shutil, sys, types

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, "..", ".."))
N2_2026_11 = os.path.join(RACINE, "Evaluation_comparative_2026-11", "03_niveau2_exactitude")
N2_TEST_A = os.path.join(RACINE, "Evaluation_comparative_2026-12", "03_niveau2_exactitude")
DONNEES = os.path.join(RACINE, "Tests_serie_lecture_2026-12")
ESSAIS = os.path.join(ICI, "..", "02_niveau1", "niveau1", "donnees_par_essai.csv")
GRAINE = 20261125
BRAS = ("FC+L", "FC")

MARQUEUR = re.compile(r"[ \t]*\(\s*extraits?\b[^()\n]*\)", re.I)
CONTROLES_SUPPL = [
    ("marqueur « (extrait… »", r"(?i)\(\s*extraits?\b"),
    ("mention de lecture (contrôle manuel)", r"(?i)page non ouverte|non ouvert|non ouvrable|page bloquée"),
]


def sha(chemin):
    return hashlib.sha256(open(chemin, "rb").read()).hexdigest()


def gel_test_A():
    """Empreintes consignées au gel du test A (empreintes_niveau2.txt)."""
    gel = {}
    for l in open(os.path.join(N2_TEST_A, "empreintes_niveau2.txt"), encoding="utf-8"):
        m = re.match(r"^([0-9a-f]{64})\s+(\S.*)$", l.strip())
        if m:
            gel[m.group(2)] = m.group(1)
    return gel


def charger_preparer_A():
    """Reprend du script du test A, sans copie, les seuls éléments utiles : CONTROLES, complement() et
    charger_nettoyer(). Le fichier est contrôlé par son empreinte du gel du test A, puis seuls ces trois blocs
    sont exécutés (le reste du script, qui écrit dans le dossier du test A, n'est jamais exécuté ; cela permet
    aussi de l'utiliser avec une version de Python antérieure à 3.12)."""
    chemin = os.path.join(N2_TEST_A, "preparer_test_A.py")
    if sha(chemin) != gel_test_A().get("preparer_test_A.py"):
        raise SystemExit("preparer_test_A.py a changé depuis le gel du test A : arrêt.")
    src = open(chemin, encoding="utf-8").read()
    blocs = []
    for debut, fin in (("CONTROLES = [", "\n]\n"), ("def complement(", "\n\n\n"), ("def sha(", "\n\n\n"),
                       ("def charger_nettoyer(", "\n\n\n")):
        i = src.index(debut)
        j = src.index(fin, i) + len(fin)
        blocs.append(src[i:j])
    mod = types.ModuleType("preparer_test_A_extraits")
    mod.__dict__.update(os=os, re=re, sys=sys, hashlib=hashlib, importlib=importlib, N2_2026_11=N2_2026_11,
                        ANONYMISER_SHA=re.search(r'ANONYMISER_SHA = "([0-9a-f]{64})"', src).group(1))
    exec(compile("\n".join(blocs), chemin, "exec"), mod.__dict__)
    return mod


def retrait_marqueur(texte):
    """Nouveau (décembre), appliqué au texte brut AVANT nettoyer() (pour que les références [n] collées au
    marqueur soient ensuite retirées normalement) : retire le marqueur « (extrait) » et ses variantes
    (« (extraits) », « (extrait ; page bloquée) »…), qui ne figurent que dans FC+M et FC+L et trahiraient le bras."""
    return MARQUEUR.sub("", texte)


def complement_decembre(texte):
    """Nouveau (décembre), après complement() du test A : deux traces du protocole repérées au premier contrôle
    (renvoi au tableau d'audit retiré ; « selon mon cadre méthodologique »). Les mentions de lecture (« non
    ouvert », etc.) sont du contenu : elles restent, et sont listées pour un contrôle manuel (aveugle partiel)."""
    texte = re.sub(r"(?i)\s*et (?:le|au) tableau d.audit", "", texte)
    return re.sub(r"(?i)selon mon cadre(?: méthodologique)?", "selon mes règles de vérification", texte)


def copier_grilles():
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
    return sorted(gel)


def main():
    A = charger_preparer_A()
    nettoyer = A.charger_nettoyer()
    grilles = copier_grilles()
    lignes = list(csv.DictReader(open(ESSAIS, encoding="utf-8"), delimiter=";"))
    choix = sorted((l for l in lignes if l["bras"] in BRAS and l["aboutie"] == "1"),
                   key=lambda l: (l["question"], l["bras"], l["modele"], l["fichier"]))
    cles = [(l["question"], l["fichier"]) for l in choix]
    if len(set(cles)) != len(cles):
        raise SystemExit("réponse aboutie en double dans donnees_par_essai.csv : arrêt.")
    rng = random.Random(GRAINE)
    ordre = list(range(len(choix)))
    rng.shuffle(ordre)
    ech = []
    for rang, i in enumerate(ordre, 1):
        l = choix[i]
        ech.append(dict(identifiant=f"L{rang:03d}", question=l["question"], bras=l["bras"], modele=l["modele"], fichier=l["fichier"]))
    ech.sort(key=lambda r: r["identifiant"])
    with open(os.path.join(ICI, "echantillon.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["identifiant", "question", "bras", "modele", "fichier"], delimiter=";")
        w.writeheader(); w.writerows(ech)

    dest = os.path.join(ICI, "notations", "reponses_anonymisees")
    os.makedirs(dest, exist_ok=True)
    controles = A.CONTROLES + CONTROLES_SUPPL
    residus, tailles, marqueurs = [], {b: [] for b in BRAS}, {b: 0 for b in BRAS}
    for r in ech:
        brut = open(os.path.join(DONNEES, r["question"], r["fichier"]), encoding="utf-8").read()
        question = brut.split("\n", 1)[0].strip()
        reponse = brut.split("----- Métadonnées de l'essai")[0]
        marqueurs[r["bras"]] += len(MARQUEUR.findall(reponse))
        texte = complement_decembre(A.complement(nettoyer(retrait_marqueur(brut))))
        open(os.path.join(dest, r["identifiant"] + ".txt"), "w", encoding="utf-8").write(
            f"Identifiant : {r['identifiant']}\nQuestion : {question}\n\n--- Réponse ---\n\n{texte}\n")
        tailles[r["bras"]].append(len(texte))
        for nom, motif in controles:
            for m in re.finditer(motif, texte):
                debut = texte.rfind("\n", 0, m.start()) + 1
                fin = texte.find("\n", m.end())
                residus.append((r["identifiant"], nom, texte[debut:fin if fin != -1 else None][:160]))

    questions = sorted({r["question"] for r in ech})
    out = ["# Contrôle de l'anonymisation (niveau 2, test de décembre)", "",
           f"{len(ech)} réponses ({', '.join(b + ' : ' + str(sum(r['bras'] == b for r in ech)) for b in BRAS)}) ; "
           f"{len(questions)} questions ; {len(grilles)} grilles copiées et contrôlées par empreinte.", "",
           "Marqueurs « (extrait…) » retirés : " + " ; ".join(f"{b} {n}" for b, n in marqueurs.items()) + ".", "",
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
    print("\n".join(out[:14]))
    print(f"résidus : {len(residus)}")


if __name__ == "__main__":
    main()
