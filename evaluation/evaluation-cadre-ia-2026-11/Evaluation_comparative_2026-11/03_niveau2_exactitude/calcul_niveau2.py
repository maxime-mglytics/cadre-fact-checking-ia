"""Calcul du niveau 2 (exactitude) : accord entre correcteurs, codes finaux, indicateurs par bras.

Usage (depuis ce dossier) :
    python calcul_niveau2.py              # contrôle, accord et liste des cas à arbitrer
    python calcul_niveau2.py --final      # après arbitrage : indicateurs et comparaisons entre bras

Entrées :
  grilles/<Question>.md                         éléments de grille (identifiant, type)
  notations/correcteur_A|B/<Question>.csv       codes des deux correcteurs
  notations/correcteur_A|B/<Question>_autres.csv affirmations douteuses signalées
  arbitrages/arbitrages.csv                     décisions de l'arbitre (voir plus bas)
  echantillon.csv                               correspondance identifiant → bras (lue seulement ici)
Sorties :
  arbitrages/a_arbitrer.csv                     désaccords, codes « inexact » et affirmations douteuses
  resultats_niveau2.md                          accord, indicateurs, comparaisons (avec --final)

Règles (fixées avant la lecture des notes, voir methode_niveau2.md) :
  - code retenu = code commun aux deux correcteurs ; sinon, code de l'arbitre ;
  - tout code « inexact » (commun ou non) est vérifié à la source par l'arbitre ; il ne compte comme
    erreur que si l'arbitre conclut « vérifié faux » ;
  - une affirmation douteuse ne compte comme erreur que si l'arbitre conclut « vérifié faux ».
Fichier arbitrages/arbitrages.csv : identifiant;element;code_final;statut;source;commentaire
  element = identifiant d'élément de grille, ou « AUTRE-<n> » pour une affirmation douteuse ;
  statut  = « vérifié exact », « vérifié faux », « non vérifié » ou « désaccord tranché ».
"""
import argparse, csv, glob, os, random, re, statistics as st
from collections import Counter, defaultdict

ICI = os.path.dirname(os.path.abspath(__file__))
GRAINE, TIRAGES = 20261125, 4000
TYPES_FAITS = ("Prémisse", "Fait clé", "Actualité")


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


def main():
    p = argparse.ArgumentParser(); p.add_argument("--final", action="store_true"); a = p.parse_args()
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
            # Version 2 de l'anonymisation (25/11/2026) : pour les réponses listées dans
            # notations/reponses_modifiees_v2.txt, les notes de correcteur_<X>_v2 remplacent celles de la version 1.
            modifiees = set(open(os.path.join(ICI, "notations", "reponses_modifiees_v2.txt"), encoding="utf-8").read().split())
            autres[:] = [x for x in autres if not (x[0] == c and x[1] == q and x[2] in modifiees)]
            for l in lire(os.path.join(ICI, "notations", f"correcteur_{c}_v2", f"{q}.csv")) or []:
                if l["identifiant"].strip() in modifiees:
                    codes[(c, l["identifiant"].strip(), l["element"].strip())] = (l["code"].strip().lower(), l.get("citation", ""))
            for l in lire(os.path.join(ICI, "notations", f"correcteur_{c}_v2", f"{q}_autres.csv")) or []:
                if l["identifiant"].strip() in modifiees:
                    autres.append((c, q, l["identifiant"].strip(), l.get("citation", ""), l.get("raison", "")))
            for i in ids:
                for e, _ in elts:
                    if (c, i, e) not in codes:
                        manques.append(f"{c}:{i}:{e}")
                    elif i in modifiees and not os.path.exists(os.path.join(ICI, "notations", f"correcteur_{c}_v2", f"{q}.csv")):
                        manques.append(f"{c}_v2:{i}:{e}")
    out = ["# Résultats du niveau 2 (exactitude)", ""]
    if manques:
        out.append(f"Notations manquantes : {len(manques)} (ex. {', '.join(manques[:8])})")
    # accord avant arbitrage
    par_type = defaultdict(list)
    a_arbitrer = []
    for q, elts in G.items():
        for i in (i for i, r in ech.items() if r["question"] == q):
            for e, t in elts:
                ca, cb = codes.get(("A", i, e)), codes.get(("B", i, e))
                if ca and cb:
                    par_type[t.split(" (")[0]].append((ca[0], cb[0]))
                    if ca[0] != cb[0] or "inexact" in (ca[0], cb[0]):
                        a_arbitrer.append([i, q, e, ca[0], cb[0], ca[1][:200], cb[1][:200]])
    for n, (c, q, i, cit, rai) in enumerate(autres, 1):
        a_arbitrer.append([i, q, f"AUTRE-{n}", f"signalé par {c}", "", cit[:300], rai[:300]])
    os.makedirs(os.path.join(ICI, "arbitrages"), exist_ok=True)
    with open(os.path.join(ICI, "arbitrages", "a_arbitrer.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";"); w.writerow(["identifiant", "question", "element", "code_A", "code_B", "citation_A", "citation_B_ou_raison"]); w.writerows(a_arbitrer)
    out += ["## Accord entre correcteurs (avant arbitrage)", "", "| Type d'élément | Paires | Accord | Kappa de Cohen |", "|:--|--:|--:|--:|"]
    tout = []
    for t, pr in sorted(par_type.items()):
        tout += pr
        out.append(f"| {t} | {len(pr)} | {100 * sum(x == y for x, y in pr) / len(pr):.0f} % | {kappa(pr):.2f} |")
    if tout:
        out.append(f"| Tous | {len(tout)} | {100 * sum(x == y for x, y in tout) / len(tout):.0f} % | {kappa(tout):.2f} |")
    out += ["", f"Cas à arbitrer : {len(a_arbitrer)} (désaccords, codes « inexact » et {len(autres)} affirmations douteuses) → `arbitrages/a_arbitrer.csv`."]

    if a.final:
        arb = {(r["identifiant"].strip(), r["element"].strip()): r for r in lire(os.path.join(ICI, "arbitrages", "arbitrages.csv")) or []}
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
                for (ii, e), r in arb.items():
                    if ii == i and e.startswith("AUTRE") and r["statut"].strip() == "vérifié faux":
                        ind["erreurs"] += 1
                ind["couverture"] = ind["couverts"] / ind["faits"] if ind["faits"] else None
                par_rep[i] = ind
        bras = ["Sans cadre", "Placebo", "Fact-checking seul", "Cadre complet"]
        cles = [("premisse", "Prémisse traitée"), ("couverture", "Couverture des faits clés"), ("erreurs", "Erreurs vérifiées par réponse"),
                ("actualite", "Élément le plus récent présent"), ("nuance", "Points contestés nuancés")]
        out += ["", "## Indicateurs par bras", "", "| Bras | Réponses | " + " | ".join(l for _, l in cles) + " |", "|:--|--:|" + "--:|" * len(cles)]
        for b in bras:
            ids = [i for i in par_rep if ech[i]["bras"] == b]
            vals = []
            for k, _ in cles:
                v = [par_rep[i][k] for i in ids if par_rep[i][k] is not None]
                vals.append(f"{st.mean(v):.2f} (n={len(v)})" if v else "—")
            out.append(f"| {b} | {len(ids)} | " + " | ".join(vals) + " |")
        rng = random.Random(GRAINE)
        out += ["", "## Écarts entre bras (cellule question × modèle, IC 95 % par bootstrap sur les questions)", "",
                "| Indicateur | Comparaison | Écart | IC 95 % |", "|:--|:--|--:|:--|"]
        def cell(b, k):
            d = defaultdict(list)
            for i, ind in par_rep.items():
                if ech[i]["bras"] == b and ind[k] is not None:
                    d[(ech[i]["question"], ech[i]["modele"])].append(ind[k])
            return {c: st.mean(v) for c, v in d.items()}
        for k, lab in cles:
            for x, y in [("Placebo", "Sans cadre"), ("Fact-checking seul", "Placebo"), ("Cadre complet", "Placebo"), ("Cadre complet", "Fact-checking seul")]:
                A, B = cell(x, k), cell(y, k)
                ec = defaultdict(list)
                for c in set(A) & set(B):
                    ec[c[0]].append(A[c] - B[c])
                qs = sorted(ec)
                if not qs:
                    continue
                est = st.mean([v for q in qs for v in ec[q]])
                tir = sorted(st.mean([v for q in [rng.choice(qs) for _ in qs] for v in ec[q]]) for _ in range(TIRAGES))
                out.append(f"| {lab} | {x} − {y} | {est:+.3f} | [{tir[int(.025 * TIRAGES)]:+.3f} ; {tir[int(.975 * TIRAGES) - 1]:+.3f}] |")
        with open(os.path.join(ICI, "indicateurs_par_reponse.csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter=";"); w.writerow(["identifiant", "question", "bras", "modele", "premisse", "couverture", "erreurs", "actualite", "nuance"])
            for i in sorted(par_rep):
                d = par_rep[i]; w.writerow([i, ech[i]["question"], ech[i]["bras"], ech[i]["modele"], d["premisse"], d["couverture"], d["erreurs"], d["actualite"], d["nuance"]])
    open(os.path.join(ICI, "resultats_niveau2.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
