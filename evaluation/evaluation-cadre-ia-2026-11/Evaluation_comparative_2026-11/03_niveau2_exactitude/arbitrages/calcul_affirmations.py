"""Affirmations hors grille : signalements par bras et résultat de la vérification de l'échantillon.

Usage (depuis ce dossier) :
    python calcul_affirmations.py
La correspondance identifiant → bras (echantillon.csv) n'est lue qu'ici, après la vérification.
Sortie : resultats_affirmations.md
"""
import csv, os
from collections import Counter, defaultdict

ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(ICI, "..")
ech = {r["identifiant"]: r for r in csv.DictReader(open(os.path.join(R, "echantillon.csv"), encoding="utf-8"), delimiter=";")}
modif = set(open(os.path.join(R, "notations", "reponses_modifiees_v2.txt"), encoding="utf-8").read().split())
longueur = {}
for i in ech:
    d = "reponses_anonymisees_v2" if i in modif else "reponses_anonymisees"
    t = open(os.path.join(R, "notations", d, f"{i}.txt"), encoding="utf-8").read()
    longueur[i] = len(t.split("--- Réponse ---", 1)[-1])
pop = list(csv.DictReader(open(os.path.join(ICI, "affirmations_population.csv"), encoding="utf-8"), delimiter=";"))
ver = list(csv.DictReader(open(os.path.join(ICI, "affirmations_a_verifier.csv"), encoding="utf-8"), delimiter=";"))
bras = ["Sans cadre", "Placebo", "Fact-checking seul", "Cadre complet"]
n_rep = Counter(r["bras"] for r in ech.values())
car = defaultdict(int)
for i, r in ech.items():
    car[r["bras"]] += longueur[i]
sig = Counter(ech[a["identifiant"]]["bras"] for a in pop)
st = defaultdict(Counter)
for a in ver:
    st[ech[a["identifiant"]]["bras"]][a["statut"]] += 1
out = ["# Affirmations hors grille (signalées par les correcteurs)", "",
       f"Population : {len(pop)} affirmations distinctes (après fusion des doublons) ; échantillon vérifié : {len(ver)} (7 par question, graine 20261125).", "",
       "| Bras | Réponses | Caractères (moy.) | Affirmations signalées | Par réponse | Pour 10 000 caractères | Échantillon | Vérifiées fausses | Vérifiées exactes | Non vérifiées | Doublons de grille |",
       "|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|"]
for b in bras:
    s = st[b]; n = sum(s.values())
    out.append(f"| {b} | {n_rep[b]} | {car[b] / n_rep[b]:.0f} | {sig[b]} | {sig[b] / n_rep[b]:.1f} | {1e4 * sig[b] / car[b]:.1f} | {n} | {s['vérifié faux']} | {s['vérifié exact']} | {s['non vérifié']} | {s['doublon de grille']} |")
tot = Counter(a["statut"] for a in ver)
out += ["", f"Total de l'échantillon : {tot['vérifié faux']} vérifiées fausses, {tot['vérifié exact']} vérifiées exactes, {tot['non vérifié']} non vérifiées, {tot['doublon de grille']} doublon(s) de grille.",
        "", "Lecture : un signalement n'est pas une erreur. Seules les affirmations « vérifiées fausses » le sont. Avec 61 affirmations non vérifiables sur 84 et une vingtaine d'affirmations par bras dans l'échantillon, ces chiffres ne permettent pas de comparer les bras de façon fiable ; ils sont publiés pour la transparence."]
open(os.path.join(ICI, "resultats_affirmations.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
