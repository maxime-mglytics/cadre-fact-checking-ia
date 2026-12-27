"""Complément du 27/12/2026, fait après coup (non prévu au plan d'analyse).

Étape 2 : recalcule la part des affirmations chiffrées sourcées appuyées sur une page ouverte,
sans compter les ouvertures qui ont échoué. Fonctionne avec les seuls fichiers de l'archive publique :
  - ouvertures.csv (ce dossier) ;
  - ../test_B/test_B_par_affirmation.csv (affirmations, liens et statut d'origine).

Usage : python recalcul_sans_echecs.py      (écrit resultats_sans_echecs.md)
Bibliothèque standard uniquement. Même définition, même bootstrap sur les questions et même graine
que ouverture_par_affirmation.py. Contrôle : avec toutes les ouvertures, on retrouve les chiffres publiés.
"""
import collections, csv, os, random
from urllib.parse import unquote, urlsplit

GRAINE, TIRAGES = 20261125, 4000
ICI = os.path.dirname(os.path.abspath(__file__))
BRAS = ["FC", "FC+M", "FC+L"]


def cle_url(u):
    p = urlsplit(u.strip())
    return (p.netloc.lower().removeprefix("www.") + unquote(p.path).rstrip("/")).lower()


def lire(chemin):
    return list(csv.DictReader(open(chemin, encoding="utf-8", newline=""), delimiter=";"))


def comptes(affs, ouvertes):
    """(bras, question, modèle) -> [appuyées sur une page ouverte, sourcées]."""
    C = collections.defaultdict(lambda: [0, 0])
    for a in affs:
        if a["statut_phrase"] not in ("page ouverte", "extrait seulement"):
            continue
        c = C[a["bras"], a["question"], a["modele"]]
        c[1] += 1
        c[0] += any(cle_url(u) in ouvertes[a["question"], a["fichier"]] for u in a["urls_phrase"].split())
    return C


def taux(C, bras, qs, modele=None):
    n = s = 0
    for q in qs:
        for m in MODELES:
            if modele in (None, m):
                x = C.get((bras, q, m), (0, 0))
                n, s = n + x[0], s + x[1]
    return 100 * n / s if s else 0.0


def ecart(C, a, b, rng):
    tir = []
    for _ in range(TIRAGES):
        ech = [rng.choice(QUESTIONS) for _ in QUESTIONS]
        tir.append(taux(C, a, ech) - taux(C, b, ech))
    tir.sort()
    return taux(C, a, QUESTIONS) - taux(C, b, QUESTIONS), tir[int(0.025 * TIRAGES)], tir[int(0.975 * TIRAGES) - 1]


affs = lire(os.path.join(ICI, "..", "test_B", "test_B_par_affirmation.csv"))
ouv = lire(os.path.join(ICI, "ouvertures.csv"))
QUESTIONS = sorted({a["question"] for a in affs})
MODELES = sorted({a["modele"] for a in affs})
toutes, reussies = collections.defaultdict(set), collections.defaultdict(set)
for o in ouv:
    toutes[o["question"], o["fichier"]].add(cle_url(o["url"]))
    if o["resultat"] == "réussie":
        reussies[o["question"], o["fichier"]].add(cle_url(o["url"]))

out = ["# Part des affirmations appuyées sur une page ouverte, sans les ouvertures échouées", "",
       "Complément du 27/12/2026, fait après coup : il ne figurait pas au plan d'analyse. Le résultat principal "
       "reste celui du plan (toutes les ouvertures). Généré par `recalcul_sans_echecs.py`.", "",
       "## Ouvertures échouées", "", "| Bras | Ouvertures | Échecs |", "|:--|--:|--:|"]
for b in BRAS:
    s = [o for o in ouv if o["bras"] == b]
    out.append(f"| {b} | {len(s)} | {sum(o['resultat'] == 'échec' for o in s)} |")
out += [f"| Total | {len(ouv)} | {sum(o['resultat'] == 'échec' for o in ouv)} |", "", "| Cause | Échecs |", "|:--|--:|"]
out += [f"| {c} | {n} |" for c, n in collections.Counter(o["cause"] for o in ouv if o["cause"]).most_common()]
for titre, O in (("Toutes les ouvertures (contrôle : chiffres déjà publiés)", toutes), ("Sans les ouvertures échouées", reussies)):
    C, rng = comptes(affs, O), random.Random(GRAINE)
    out += ["", "## " + titre, "", "| Bras | " + " | ".join(MODELES) + " | Tous |", "|:--|" + "--:|" * (len(MODELES) + 1)]
    for b in BRAS:
        out.append(f"| {b} | " + " | ".join(f"{taux(C, b, QUESTIONS, m):.1f} %" for m in MODELES) + f" | {taux(C, b, QUESTIONS):.1f} % |")
    out += ["", "| Comparaison | Écart (points) | IC 95 % |", "|:--|--:|:--|"]
    for a in ("FC+M", "FC+L"):
        e, lo, hi = ecart(C, a, "FC", rng)
        out.append(f"| {a} − FC | {e:+.1f} | [{lo:+.1f} ; {hi:+.1f}] |")
open(os.path.join(ICI, "resultats_sans_echecs.md"), "w", encoding="utf-8", newline="").write("\n".join(out) + "\n")
print("\n".join(out))
