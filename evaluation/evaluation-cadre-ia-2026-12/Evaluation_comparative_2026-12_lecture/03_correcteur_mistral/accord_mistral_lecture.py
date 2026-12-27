"""Correcteur Mistral au niveau 2 du test de décembre (FC+L contre FC) : copie de accord_mistral.py (pilote, inchangé),
dont seuls changent le dossier (04_niveau2), les bras (FC+L, FC), les intitulés et le fichier de sortie ;
ajout : contrôle de la non-infériorité de couverture (marge −3 pts) selon chaque correcteur.

Ancien en-tête :
Pilote du correcteur Mistral : accord avec les correcteurs Claude, effet sur les conclusions, autopréférence.

Le résultat de référence reste celui des correcteurs Claude après arbitrage (`calcul_niveau2_test_A.py`) :
ce script ne le modifie pas et ne le remplace pas. Il calcule (plan_pilote.md, § 4) :
  1. l'accord sur les codes de grille : A–B (Claude–Claude), A–M, B–M, et code final Claude–M ;
  2. la couverture des faits clés par bras et modèle, selon Claude (final) et selon Mistral (brut) ;
  3. l'écart R+ − FC selon chaque correcteur (cellule question × modèle, bootstrap sur les questions) ;
  4. l'indice d'autopréférence : écart de couverture Mistral − Claude sur les réponses de Mistral Large 4,
     moins le même écart sur les réponses de GLM 5.3 (bootstrap sur les questions) ;
  5. avec --tirage : un échantillon de désaccords Claude–Mistral à arbitrer à l'aveugle (sans le nom des
     correcteurs, ni le bras, ni le modèle ; la clé est dans un fichier à part, lu seulement par ce calcul).

Usage (depuis ce dossier) :
    python -I accord_mistral.py --notations pilote_test_A/correcteur_M --sortie pilote_test_A [--tirage]
"""
import argparse, csv, os, random, statistics as st, sys
from collections import defaultdict

sys.dont_write_bytecode = True
for _flux in (sys.stdout, sys.stderr):
    _flux.reconfigure(encoding="utf-8", errors="replace")
ICI = os.path.dirname(os.path.abspath(__file__))
N2 = os.path.normpath(os.path.join(ICI, "..", "04_niveau2"))
sys.path.insert(0, N2)
from calcul_niveau2_lecture import TYPES_FAITS, ecrire_csv, grilles, kappa, lire  # noqa: E402

GRAINE, TIRAGES, ECHANTILLON_ARBITRAGE = 20261125, 4000, 30
MODELES = {"mistral-large-4": "Large 4", "zai-glm-5-3": "GLM 5.3"}


def codes_correcteur(dossier, G):
    out = {}
    for q in G:
        for l in lire(os.path.join(dossier, f"{q}.csv")) or []:
            out[(l["identifiant"].strip(), l["element"].strip())] = l["code"].strip().lower()
    return out


def couverture(codes, ids, G, ech):
    """Couverture des faits clés par réponse, d'après un dictionnaire de codes (identifiant, élément) -> code."""
    out = {}
    for i in ids:
        faits = couverts = 0
        for e, t in G[ech[i]["question"]]:
            c = codes.get((i, e))
            if c is None or c == "non_applicable" or not t.startswith(TYPES_FAITS):
                continue
            faits += 1
            couverts += c == "exact"
        out[i] = couverts / faits if faits else None
    return out


def boot(par_cellule, rng):
    """Moyenne et IC 95 % ; par_cellule : {question : [valeurs]} ; bootstrap sur les questions."""
    qs = sorted(q for q, v in par_cellule.items() if v)
    if not qs:
        return None
    est = st.mean([v for q in qs for v in par_cellule[q]])
    tir = sorted(st.mean([v for q in [rng.choice(qs) for _ in qs] for v in par_cellule[q]]) for _ in range(TIRAGES))
    return est, tir[int(.025 * TIRAGES)], tir[int(.975 * TIRAGES) - 1]


def ecart_bras(cov, ech, a, b, rng):
    cell = defaultdict(list)
    for i, v in cov.items():
        if v is not None:
            cell[(ech[i]["question"], ech[i]["modele"], ech[i]["bras"])].append(v)
    par_q = defaultdict(list)
    for (q, m, br), v in cell.items():
        if br == a and (q, m, b) in cell:
            par_q[q].append(st.mean(v) - st.mean(cell[(q, m, b)]))
    return boot(par_q, rng)


def fmt(r, pts=True):
    if not r:
        return "—"
    k = 100 if pts else 1
    return f"{k * r[0]:+.1f} [{k * r[1]:+.1f} ; {k * r[2]:+.1f}]"


def nonInf(r):
    if not r:
        return "non calculable"
    return "vérifiée" if r[1] > -0.03 else "non vérifiée"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--notations", required=True, help="dossier des CSV du correcteur Mistral")
    p.add_argument("--sortie", required=True)
    p.add_argument("--tirage", action="store_true", help="tirer l'échantillon de désaccords à arbitrer")
    a = p.parse_args()
    G = grilles()
    ech = {r["identifiant"]: r for r in csv.DictReader(open(os.path.join(N2, "echantillon.csv"), encoding="utf-8"),
                                                        delimiter=";")}
    A = codes_correcteur(os.path.join(N2, "notations", "correcteur_A"), G)
    B = codes_correcteur(os.path.join(N2, "notations", "correcteur_B"), G)
    M = codes_correcteur(a.notations, G)
    arb = {(r["identifiant"].strip(), r["element"].strip()): r["code_final"].strip().lower()
           for r in lire(os.path.join(N2, "arbitrages", "arbitrages.csv")) or []}
    F = {}  # code final Claude : commun à A et B, sinon arbitrage
    for k, ca in A.items():
        if k in arb:
            F[k] = arb[k]
        elif B.get(k) == ca:
            F[k] = ca
    ids = sorted(ech)
    manque_M = sum((i, e) not in M for i in ids for e, _ in G[ech[i]["question"]])
    rng = random.Random(GRAINE)
    out = ["# Correcteur Mistral, niveau 2 du test de décembre : accord avec Claude et robustesse des conclusions", "",
           f"{len(ids)} réponses du test de décembre (FC+L et FC) ; codes Mistral manquants : {manque_M}. Graine {GRAINE}, "
           f"{TIRAGES} tirages. Généré par `accord_mistral_lecture.py`. **Résultat complémentaire : la référence reste "
           f"la notation Claude après arbitrage.**", "",
           "## 1. Accord sur les codes de grille", "", "| Paire | Paires de codes | Accord | Kappa |", "|:--|--:|--:|--:|"]
    for nom, X, Y in (("Claude A – Claude B (rappel)", A, B), ("Claude A – Mistral", A, M),
                      ("Claude B – Mistral", B, M), ("Claude final – Mistral", F, M)):
        pr = [(X[k], Y[k]) for k in X if k in Y]
        if pr:
            out.append(f"| {nom} | {len(pr)} | {100 * sum(x == y for x, y in pr) / len(pr):.1f} % | {kappa(pr):.2f} |")
    covF, covM = couverture(F, ids, G, ech), couverture(M, ids, G, ech)
    out += ["", "## 2. Couverture des faits clés", "", "| Bras | Modèle | Réponses | Claude (final) | Mistral |",
            "|:--|:--|--:|--:|--:|"]
    for b in ("FC+L", "FC"):
        for m in MODELES:
            sel = [i for i in ids if ech[i]["bras"] == b and ech[i]["modele"] == m]
            vf = [covF[i] for i in sel if covF[i] is not None]
            vm = [covM[i] for i in sel if covM[i] is not None]
            out.append(f"| {b} | {MODELES[m]} | {len(sel)} | {100 * st.mean(vf):.1f} % | "
                       + (f"{100 * st.mean(vm):.1f} % |" if vm else "— |"))
    out += ["", "## 3. Écart FC+L − FC sur la couverture (points, IC 95 % ; marge de non-infériorité −3 pts)", "",
            "| Correcteur | Écart FC+L − FC | Non-infériorité (borne basse > −3 pts) |", "|:--|--:|:--|",
            *[f"| {nom} | {fmt(e)} | {nonInf(e)} |" for nom, e in (
                ("Claude, après arbitrage (référence)", ecart_bras(covF, ech, 'FC+L', 'FC', rng)),
                ("Claude A seul", ecart_bras(couverture(A, ids, G, ech), ech, 'FC+L', 'FC', rng)),
                ("Claude B seul", ecart_bras(couverture(B, ids, G, ech), ech, 'FC+L', 'FC', rng)),
                ("Mistral seul", ecart_bras(covM, ech, 'FC+L', 'FC', rng)))]]
    # 4. Autopréférence : (Mistral − Claude) sur Large 4, moins (Mistral − Claude) sur GLM
    d = defaultdict(lambda: defaultdict(list))
    for i in ids:
        if covF[i] is not None and covM[i] is not None:
            d[ech[i]["modele"]][ech[i]["question"]].append(covM[i] - covF[i])
    par_q = defaultdict(list)
    for q in set(d["mistral-large-4"]) & set(d["zai-glm-5-3"]):
        par_q[q].append(st.mean(d["mistral-large-4"][q]) - st.mean(d["zai-glm-5-3"][q]))
    out += ["", "## 4. Indice d'autopréférence", "",
            "| Mesure | Points [IC 95 %] |", "|:--|--:|",
            f"| Mistral − Claude, réponses de Large 4 | {fmt(boot(d['mistral-large-4'], rng))} |",
            f"| Mistral − Claude, réponses de GLM 5.3 | {fmt(boot(d['zai-glm-5-3'], rng))} |",
            f"| Différence (Large 4 − GLM) | {fmt(boot(par_q, rng))} |", "",
            "Lecture (plan_pilote.md, § 4) : une différence positive dont l'IC exclut 0 indique que Mistral note "
            "plus favorablement les réponses de son propre modèle que Claude ne le fait."]
    desaccords = [(i, e, F[(i, e)], M[(i, e)]) for (i, e) in sorted(F) if (i, e) in M and F[(i, e)] != M[(i, e)]]
    out += ["", f"Désaccords Claude final – Mistral sur les codes de grille : {len(desaccords)}."]
    if a.tirage:
        rt = random.Random(GRAINE)
        tires = rt.sample(desaccords, min(ECHANTILLON_ARBITRAGE, len(desaccords)))
        travail, cle = [], []
        for n, (i, e, cf, cm) in enumerate(tires, 1):
            ordre = rt.random() < .5  # ordre des deux codes tiré au hasard : l'arbitre ne sait pas qui a dit quoi
            c1, c2 = (cf, cm) if ordre else (cm, cf)
            travail.append([f"D{n:02d}", i, ech[i]["question"], e, c1, c2, "", "", ""])
            cle.append([f"D{n:02d}", "Claude" if ordre else "Mistral", "Mistral" if ordre else "Claude"])
        ecrire_csv(os.path.join(ICI, a.sortie, "desaccords_a_arbitrer.csv"),
                   ["cle", "identifiant", "question", "element", "code_1", "code_2", "code_retenu", "source", "citation_source"],
                   travail)
        ecrire_csv(os.path.join(ICI, a.sortie, "_cle_desaccords.csv"), ["cle", "code_1", "code_2"], cle)
        out.append(f"Échantillon tiré pour arbitrage à l'aveugle : {len(tires)} → `desaccords_a_arbitrer.csv` "
                   f"(clé : `_cle_desaccords.csv`, à ne pas ouvrir avant la fin de l'arbitrage).")
    os.makedirs(os.path.join(ICI, a.sortie), exist_ok=True)
    with open(os.path.join(ICI, a.sortie, "resultats_mistral_niveau2.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
