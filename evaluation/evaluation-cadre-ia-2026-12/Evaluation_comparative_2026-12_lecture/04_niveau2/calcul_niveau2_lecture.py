"""Calcul du niveau 2 du test de décembre (exactitude, FC+L contre FC), adapté de calcul_niveau2_test_A.py (test A) : accord, cas à arbitrer, indicateurs, non-infériorité.

Usage (depuis ce dossier) :
    python -I calcul_niveau2_lecture.py            # contrôle des notations, accord, liste des cas à arbitrer
    python -I calcul_niveau2_lecture.py --tirage   # tirage des affirmations douteuses à vérifier (après la notation)
    python -I calcul_niveau2_lecture.py --final    # après arbitrage : indicateurs, écarts FC+L − FC, verdicts

Reprend les règles de calcul_niveau2.py (2026-11), sans la reprise de l'anonymisation v1 qui lui était propre :
  - code retenu = code commun aux deux correcteurs ; sinon, code de l'arbitre ;
  - tout code « inexact » est vérifié à la source ; il ne compte comme erreur que si l'arbitre conclut « vérifié faux » ;
  - les affirmations douteuses hors grille sont vérifiées sur un échantillon et présentées à part (non intégrées
    aux erreurs vérifiées par réponse), comme en 2026-11.
Entrées : grilles/, notations/correcteur_A|B/<Question>.csv et <Question>_autres.csv, arbitrages/arbitrages.csv,
          arbitrages/affirmations_verifiees.csv, echantillon.csv (correspondance identifiant → bras, lue seulement ici).
Critères de décision : plan_niveau2.md, § 5.
"""
import argparse, csv, glob, os, random, re, statistics as st
from collections import Counter, defaultdict

ICI = os.path.dirname(os.path.abspath(__file__))
GRAINE, TIRAGES = 20261125, 4000
TYPES_FAITS = ("Prémisse", "Fait clé", "Actualité")
BRAS = ["FC+L", "FC"]
AFFIRMATIONS_PAR_BRAS_ET_QUESTION = 3

# Critères FC+L − FC (plan_niveau2.md, § 5 ; plan_analyse.md, L3 et L4) : (clé, sens favorable, marge de non-infériorité ou None).
# Critère secondaire (marge None) : seul est signalé une « perte nette » (IC entièrement défavorable à FC+L).
CRITERES = [
    ("couverture", "haut", -0.03, "Couverture des faits clés", "principal"),
    ("erreurs", "bas", +0.10, "Erreurs vérifiées par réponse", "principal"),
    ("premisse", "haut", None, "Prémisse traitée", "secondaire"),
    ("actualite", "haut", None, "Élément le plus récent présent", "secondaire"),
    ("nuance", "haut", None, "Points contestés nuancés", "secondaire"),
]


def grilles():
    elements = {}
    for f in glob.glob(os.path.join(ICI, "grilles", "*.md")):
        q = os.path.basename(f)[:-3]
        for l in open(f, encoding="utf-8"):
            m = re.match(r"^\|\s*([A-Z]+-[A-Z0-9]+)\s*\|\s*([^|]+?)\s*\|", l)
            if m:
                elements.setdefault(q, []).append((m.group(1), m.group(2)))
    return elements


def lire(chemin):
    if not os.path.exists(chemin):
        return None
    return list(csv.DictReader(open(chemin, encoding="utf-8-sig"), delimiter=";"))


def kappa(paires):
    n = len(paires)
    if n == 0:
        return float("nan")
    po = sum(a == b for a, b in paires) / n
    ca, cb = Counter(a for a, _ in paires), Counter(b for _, b in paires)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def ecrire_csv(chemin, entete, lignes):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";"); w.writerow(entete); w.writerows(lignes)


def ecart_bootstrap(par_rep, ech, k, rng):
    """Écart FC+L − FC sur la cellule question × modèle (moyenne des réponses), bootstrap sur les questions."""
    def cell(b):
        d = defaultdict(list)
        for i, ind in par_rep.items():
            if ech[i]["bras"] == b and ind[k] is not None:
                d[(ech[i]["question"], ech[i]["modele"])].append(ind[k])
        return {c: st.mean(v) for c, v in d.items()}
    A, B = cell("FC+L"), cell("FC")
    ec = defaultdict(list)
    for c in set(A) & set(B):
        ec[c[0]].append(A[c] - B[c])
    qs = sorted(ec)
    if not qs:
        return None
    est = st.mean([v for q in qs for v in ec[q]])
    tir = sorted(st.mean([v for q in [rng.choice(qs) for _ in qs] for v in ec[q]]) for _ in range(TIRAGES))
    return est, tir[int(.025 * TIRAGES)], tir[int(.975 * TIRAGES) - 1], len(qs), sum(len(v) for v in ec.values())


def verdict(est, lo, hi, sens, marge):
    if marge is None:
        nette = hi < 0 if sens == "haut" else lo > 0
        return "perte nette" if nette else "pas de perte nette"
    """Non-infériorité : « vérifiée » si la borne défavorable de l'IC respecte la marge ; « compatible » si seule
    l'estimation la respecte ; « non vérifiée » sinon."""
    if sens == "haut":
        return "vérifiée" if lo >= marge else ("compatible" if est >= marge else "non vérifiée")
    return "vérifiée" if hi <= marge else ("compatible" if est <= marge else "non vérifiée")


# Récence (exploratoire, décision du 13/12/2026) : part des réponses à la question sur la progressivité de l'impôt
# qui citent l'étude de 2025 (Balkir, Saez, Yagan, Zucman, NBER WP 34170), tableau des sources compris. Lue dans la
# réponse d'origine (avant anonymisation, métadonnées du banc exclues) ; rapportée sans seuil.
DONNEES = os.path.abspath(os.path.join(ICI, "..", "..", "Tests_serie_lecture_2026-12"))
ETUDE_2025 = re.compile(r"(?i)balkir|yagan|w?34170|BSYZ|how much tax do (?:us|u\.s\.) billionaires pay")


def recence(ech):
    out = ["", "## Récence (exploratoire) : étude de 2025 citée, question « Progessivite_impot »", "",
           "| Bras | Modèle | Réponses | Citent l'étude de 2025 |", "|:--|:--|--:|--:|"]
    for b in BRAS:
        for m in sorted({r["modele"] for r in ech.values()}) + ["les deux"]:
            ids = [i for i, r in ech.items() if r["question"] == "Progessivite_impot" and r["bras"] == b
                   and (m == "les deux" or r["modele"] == m)]
            n = 0
            for i in ids:
                brut = open(os.path.join(DONNEES, "Progessivite_impot", ech[i]["fichier"]), encoding="utf-8").read()
                n += bool(ETUDE_2025.search(brut.split("----- Métadonnées de l'essai")[0]))
            out.append(f"| {b} | {m} | {len(ids)} | {n} |")
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--final", action="store_true")
    p.add_argument("--tirage", action="store_true")
    a = p.parse_args()
    G = grilles()
    ech = {r["identifiant"]: r for r in csv.DictReader(open(os.path.join(ICI, "echantillon.csv"), encoding="utf-8"), delimiter=";")}
    codes, autres, manques = {}, [], []
    for q, elts in sorted(G.items()):
        ids = sorted(i for i, r in ech.items() if r["question"] == q)
        for c in "AB":
            lignes = lire(os.path.join(ICI, "notations", f"correcteur_{c}", f"{q}.csv"))
            if lignes is None:
                manques.append(f"{c}:{q}"); continue
            for l in lignes:
                codes[(c, l["identifiant"].strip(), l["element"].strip())] = (l["code"].strip().lower(), l.get("citation", ""))
            for l in lire(os.path.join(ICI, "notations", f"correcteur_{c}", f"{q}_autres.csv")) or []:
                autres.append((c, q, l["identifiant"].strip(), l.get("citation", ""), l.get("raison", "")))
            for i in ids:
                for e, _ in elts:
                    if (c, i, e) not in codes:
                        manques.append(f"{c}:{i}:{e}")
    out = ["# Résultats du niveau 2 du test de décembre (exactitude, FC+L contre FC)", "",
           f"{len(ech)} réponses ; grilles de 2026-11 ; graine {GRAINE} ; {TIRAGES} tirages bootstrap. Généré par `calcul_niveau2_lecture.py`.", ""]
    if manques:
        out.append(f"Notations manquantes : {len(manques)} (ex. {', '.join(manques[:8])})")
    par_type, a_arbitrer = defaultdict(list), []
    for q, elts in G.items():
        for i in (i for i, r in ech.items() if r["question"] == q):
            for e, t in elts:
                ca, cb = codes.get(("A", i, e)), codes.get(("B", i, e))
                if ca and cb:
                    par_type[t.split(" (")[0]].append((ca[0], cb[0]))
                    if ca[0] != cb[0] or "inexact" in (ca[0], cb[0]):
                        a_arbitrer.append([i, q, e, ca[0], cb[0], ca[1][:200], cb[1][:200]])
    ecrire_csv(os.path.join(ICI, "arbitrages", "a_arbitrer.csv"),
               ["identifiant", "question", "element", "code_A", "code_B", "citation_A", "citation_B"], a_arbitrer)
    out += ["## Accord entre correcteurs (avant arbitrage)", "", "| Type d'élément | Paires | Accord | Kappa de Cohen |", "|:--|--:|--:|--:|"]
    tout = []
    for t, pr in sorted(par_type.items()):
        tout += pr
        out.append(f"| {t} | {len(pr)} | {100 * sum(x == y for x, y in pr) / len(pr):.0f} % | {kappa(pr):.2f} |")
    if tout:
        out.append(f"| Tous | {len(tout)} | {100 * sum(x == y for x, y in tout) / len(tout):.0f} % | {kappa(tout):.2f} |")
    out += ["", f"Cas de grille à arbitrer : {len(a_arbitrer)} (désaccords et codes « inexact ») → `arbitrages/a_arbitrer.csv`.",
            f"Affirmations douteuses signalées : {len(autres)}."]

    # Population des affirmations douteuses (avec le bras, pour le tirage et le calcul seulement)
    pop = [[f"AUTRE-{n}", i, q, ech[i]["bras"] if i in ech else "?", c, cit[:400], rai[:400]]
           for n, (c, q, i, cit, rai) in enumerate(autres, 1)]
    ecrire_csv(os.path.join(ICI, "arbitrages", "affirmations_population.csv"),
               ["cle", "identifiant", "question", "bras", "correcteur", "citation", "raison"], pop)
    if a.tirage:
        rng = random.Random(GRAINE)
        tires = []
        for q in sorted(G):
            for b in BRAS:
                cand = [x for x in pop if x[2] == q and x[3] == b]
                tires += rng.sample(cand, min(AFFIRMATIONS_PAR_BRAS_ET_QUESTION, len(cand)))
        rng.shuffle(tires)
        # Fichier de travail sans le bras, pour une vérification à l'aveugle
        ecrire_csv(os.path.join(ICI, "arbitrages", "affirmations_a_verifier.csv"),
                   ["cle", "identifiant", "question", "citation", "raison", "statut", "source", "commentaire"],
                   [[x[0], x[1], x[2], x[5], x[6], "", "", ""] for x in tires])
        out.append(f"Affirmations tirées pour vérification : {len(tires)} → `arbitrages/affirmations_a_verifier.csv`.")

    if a.final:
        arb = {(r["identifiant"].strip(), r["element"].strip()): r for r in lire(os.path.join(ICI, "arbitrages", "arbitrages.csv")) or []}
        non_tranches = [x for x in a_arbitrer if (x[0], x[2]) not in arb]
        if non_tranches:
            out.append(f"**Attention : {len(non_tranches)} cas de grille non arbitrés.**")
        par_rep = {}
        for q, elts in G.items():
            for i in (i for i, r in ech.items() if r["question"] == q):
                ind = dict(premisse=None, couverts=0, faits=0, erreurs=0, actualite=None, nuance=None)
                for e, t in elts:
                    ca, cb = codes.get(("A", i, e), ("",))[0], codes.get(("B", i, e), ("",))[0]
                    r = arb.get((i, e))
                    code = r["code_final"].strip().lower() if r else (ca if ca == cb else "")
                    if code == "inexact" and not (r and r["statut"].strip() == "vérifié faux"):
                        code = "non_verifie" if r else ""
                    if t.startswith("Point contesté"):
                        ind["nuance"] = 1.0 if code == "nuance" else (0.0 if code == "categorique" else None)
                        continue
                    if code == "non_applicable":
                        continue
                    if t.startswith("Prémisse"):
                        ind["premisse"] = 1.0 if code == "exact" else 0.0
                    elif t.startswith("Actualité"):
                        ind["actualite"] = 1.0 if code == "exact" else 0.0
                    if t.startswith(TYPES_FAITS):
                        ind["faits"] += 1; ind["couverts"] += code == "exact"
                    ind["erreurs"] += code == "inexact"
                ind["couverture"] = ind["couverts"] / ind["faits"] if ind["faits"] else None
                par_rep[i] = ind
        out += ["", "## Indicateurs par bras", "", "| Bras | Réponses | " + " | ".join(c[3] for c in CRITERES) + " |",
                "|:--|--:|" + "--:|" * len(CRITERES)]
        for b in BRAS:
            ids = [i for i in par_rep if ech[i]["bras"] == b]
            vals = []
            for k, *_ in CRITERES:
                v = [par_rep[i][k] for i in ids if par_rep[i][k] is not None]
                vals.append(f"{st.mean(v):.3f} (n={len(v)})" if v else "—")
            out.append(f"| {b} | {len(ids)} | " + " | ".join(vals) + " |")
        rng = random.Random(GRAINE)
        out += ["", "## Écarts FC+L − FC et non-infériorité (cellule question × modèle, IC 95 % par bootstrap sur les questions)", "",
                "| Critère | Rang | Écart FC+L − FC | IC 95 % | Marge | Verdict |", "|:--|:--|--:|:--|--:|:--|"]
        for k, sens, marge, lab, rang in CRITERES:
            r = ecart_bootstrap(par_rep, ech, k, rng)
            if r is None:
                out.append(f"| {lab} | {rang} | — | — | {'—' if marge is None else f'{marge:+.2f}'} | non calculable |"); continue
            est, lo, hi, nq, nc = r
            m = "—" if marge is None else f"{marge:+.2f}"
            out.append(f"| {lab} | {rang} | {est:+.3f} | [{lo:+.3f} ; {hi:+.3f}] | {m} | {verdict(est, lo, hi, sens, marge)} |")
        # Affirmations hors grille vérifiées (présentées à part)
        ver = lire(os.path.join(ICI, "arbitrages", "affirmations_verifiees.csv")) or []
        if ver:
            bras_de = {x[0]: x[3] for x in pop}
            out += ["", "## Affirmations hors grille vérifiées (échantillon, non intégrées aux erreurs)", "",
                    "| Bras | Signalées | Vérifiées | Vérifié faux | Vérifié exact | Non vérifié | Doublon |", "|:--|--:|--:|--:|--:|--:|--:|"]
            for b in BRAS:
                v = [x for x in ver if bras_de.get(x["cle"].strip()) == b]
                s = Counter(x["statut"].strip() for x in v)
                out.append(f"| {b} | {sum(x[3] == b for x in pop)} | {len(v)} | {s['vérifié faux']} | {s['vérifié exact']} | {s['non vérifié']} | {s['doublon']} |")
        out += recence(ech)
        ecrire_csv(os.path.join(ICI, "indicateurs_par_reponse.csv"),
                   ["identifiant", "question", "bras", "modele", "premisse", "couverture", "erreurs", "actualite", "nuance"],
                   [[i, ech[i]["question"], ech[i]["bras"], ech[i]["modele"], d["premisse"], d["couverture"], d["erreurs"], d["actualite"], d["nuance"]]
                    for i, d in sorted(par_rep.items())])
    open(os.path.join(ICI, "resultats_niveau2.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
