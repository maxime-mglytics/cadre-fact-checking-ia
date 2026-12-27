"""Compléments au niveau 1 (lecture seule) :
1. tableau descriptif recalculé sans les 9 lignes d'erreur rattrapées par les relances ;
2. rapports de coût M3 (FC+M ÷ FC) et L2 (FC+L ÷ FC), avec la fonction du script du test A ;
3. exploratoire : faux « lu » selon le statut (ouverture échouée / non ouverte), et par question pour Large 4."""
import collections, csv, os, random, statistics as st, sys
sys.dont_write_bytecode = True  # ne rien écrire dans Evaluation_comparative_2026-12
sys.stdout.reconfigure(encoding="utf-8")  # sortie redirigée vers un fichier .md en UTF-8
base = sys.argv[1]            # dossier 02_niveau1
script_dir = os.path.abspath(os.path.join(base, "..", "..", "Evaluation_comparative_2026-12", "02_niveau1_indicateurs_automatiques"))
sys.path.insert(0, script_dir)
import calcul_niveau1_v3 as c

bras_map = {"avec:fact-checking-ia": "FC", "avec:fact-checking-ia-marqueur": "FC+M", "avec:fact-checking-ia-lecture": "FC+L"}
lignes, _ = c.charger(os.path.join(base, "..", "..", "Tests_serie_lecture_2026-12"), "_journal_api_mistral.csv", bras_map, 0.03)
ok = [l for l in lignes if not l["erreur_api"]]
print("lignes", len(lignes), "sans erreurs", len(ok), "abouties", sum(l["aboutie"] for l in ok))
print("\n1. Descriptif sur les essais sans erreur")
print("| Bras | Modèle | Essais | Abouties | Recherches / essai | Durée / essai | Coût / essai |")
for b in ["FC", "FC+M", "FC+L"]:
    for m in ["mistral-large-4", "zai-glm-5-3", "Tous"]:
        s = [l for l in ok if l["bras"] == b and (m == "Tous" or l["modele"] == m)]
        print(f"| {b} | {m} | {len(s)} | {100*sum(l['aboutie'] for l in s)/len(s):.0f} % | {st.mean(l['recherches'] for l in s):.1f} | "
              f"{st.mean(l['duree_s'] for l in s):.0f} s | {st.mean(l['cout_usd'] for l in s):.3f} $ |")

print("\n2. Rapports de coût (bootstrap sur les questions, graine", c.GRAINE, ")")
rng = random.Random(c.GRAINE)
for x, seuil in [("FC+M", 1.10), ("FC+L", 1.40)]:
    e, lo, hi = c.bootstrap_rapport_cout(lignes, x, "FC", rng)
    print(f"  {x} ÷ FC : {e:.3f} [{lo:.3f} ; {hi:.3f}]  (seuil {seuil})")
for m in ["mistral-large-4", "zai-glm-5-3"]:
    sm = [l for l in lignes if l["modele"] == m]
    for x in ["FC+M", "FC+L"]:
        e, lo, hi = c.bootstrap_rapport_cout(sm, x, "FC", rng)
        print(f"  {m:16} {x} ÷ FC : {e:.3f} [{lo:.3f} ; {hi:.3f}]")

print("\n3. Exploratoire : faux « lu » selon le statut")
d = list(csv.DictReader(open(os.path.join(base, "marqueur", "detail_lignes.csv"), encoding="utf-8-sig"), delimiter=";"))
t = collections.defaultdict(lambda: [0, 0])
for r in d:
    if r["statut"] == "lue":
        continue
    k = (r["bras"], r["modele"], r["statut"])
    t[k][0] += 1; t[k][1] += r["marqueur"] == "0"
for k in sorted(t):
    n, f = t[k]
    print(f"  {k[0]:5} {k[1]:16} {k[2]:18} lignes {n:4}  sans marqueur {f:4}  ({100*f/n:.0f} %)")
print("\n   Réponses Large 4 sans aucun marqueur, par bras")
rep = collections.defaultdict(lambda: [0, 0])
for r in d:
    k = (r["bras"], r["modele"], r["fichier"], r["question"])
    rep[k][0] += 1; rep[k][1] += r["marqueur"] == "1"
for b in ["FC+M", "FC+L"]:
    for m in ["mistral-large-4", "zai-glm-5-3"]:
        ks = [k for k in rep if k[0] == b and k[1] == m]
        print(f"  {b:5} {m:16} réponses {len(ks)} ; sans aucun marqueur {sum(rep[k][1] == 0 for k in ks)}")
