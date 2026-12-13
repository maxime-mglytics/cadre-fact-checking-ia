"""Indicateurs automatiques (niveau 1) de l'évaluation comparative du cadre MgLytics.

Usage (depuis ce dossier) :
    python calcul_niveau1.py --donnees ../../Tests_serie_12_questions

Entrées : le journal du banc (_journal_api_mistral.csv) et les fichiers JSON des essais.
Sorties (dans ce dossier) :
    donnees_par_essai.csv   une ligne par essai final (après relance éventuelle)
    resultats_niveau1.md    tableaux par bras et par modèle, écarts entre bras avec IC 95 %

Le calcul est déterministe (graine fixe). Aucune réponse n'est lue ni jugée : seuls des
comptages issus du journal et des JSON sont utilisés. Définitions dans methode_niveau1.md.
"""
import argparse, csv, glob, json, os, random, statistics as st
from urllib.parse import urlsplit, unquote

GRAINE = 20261125
TIRAGES = 4000
BRAS = {"sans": "Sans cadre", "avec:placebo": "Placebo",
        "avec:fact-checking-ia": "Fact-checking seul", "avec": "Cadre complet"}
ORDRE = ["Sans cadre", "Placebo", "Fact-checking seul", "Cadre complet"]
SEUIL_ABOUTIE = 1000  # caractères : en dessous, la réponse n'est pas considérée comme aboutie


def nombre(v):
    return float(v.replace(",", ".")) if v not in (None, "") else 0.0


def cle_url(u):
    p = urlsplit(u.strip())
    return (p.netloc.lower().removeprefix("www.") + unquote(p.path).rstrip("/")).lower()


def pages_ouvertes(chemin_json):
    """Nombre de liens cités dont la page a été ouverte par le modèle (appel web_search avec « url »)."""
    d = json.load(open(chemin_json, encoding="utf-8"))
    ouvertes = set()
    for r in d.get("recherches", []):
        a = (r.get("detail") or {}).get("arguments") if isinstance(r, dict) else None
        try:
            a = json.loads(a) if isinstance(a, str) else a
        except ValueError:
            a = {}
        if isinstance(a, dict) and a.get("url"):
            ouvertes.add(cle_url(a["url"]))
    return sum(cle_url(l["url"]) in ouvertes for l in d.get("liens", []))


def charger(donnees):
    journal = list(csv.DictReader(open(os.path.join(donnees, "_journal_api_mistral.csv"),
                                       encoding="utf-8-sig"), delimiter=";"))
    lignes = []
    for x in journal:
        if "tentative1_vide" in x["fichier"]:
            continue  # tentative relancée : seule la tentative finale compte
        js = os.path.join(donnees, x["dossier"], x["fichier"][:-4] + ".json")
        erreur = x["fin"].startswith("erreur")
        aboutie = x["fin"] == "ok" and nombre(x["caracteres"]) > SEUIL_ABOUTIE
        n = nombre(x["sources_citees"])
        lignes.append(dict(
            question=x["dossier"], modele=x["modele"], bras=BRAS[x["bras"]], fichier=x["fichier"],
            horodatage=x["horodatage"], tentative=x["tentative"], fin=x["fin"], erreur_api=int(erreur),
            aboutie=int(aboutie), caracteres=int(nombre(x["caracteres"])), recherches=int(nombre(x["recherches"])),
            liens_cites=int(n), liens_hors_resultats=int(nombre(x["liens_hors_resultats"])),
            liens_morts=int(nombre(x["liens_morts"])), liens_indetermines=int(nombre(x["liens_indetermines"])),
            liens_pages_ouvertes=pages_ouvertes(js) if os.path.exists(js) and not erreur else 0,
            duree_s=nombre(x["duree_s"]), cout_usd=nombre(x["cout_estime_usd"])))
    return lignes


def resume(sel):
    ab = [s for s in sel if s["aboutie"]]
    L = sum(s["liens_cites"] for s in ab)
    pct = lambda k: 100 * sum(s[k] for s in ab) / L if L else 0.0
    return dict(n=len(sel), erreurs=sum(s["erreur_api"] for s in sel),
                aboutie=100 * len(ab) / len(sel) if sel else 0,
                sources=st.mean([s["liens_cites"] for s in ab]) if ab else 0,
                sourcees=100 * sum(s["liens_cites"] > 0 for s in ab) / len(ab) if ab else 0,
                liens=L, hors=pct("liens_hors_resultats"), morts=pct("liens_morts"), ouvertes=pct("liens_pages_ouvertes"),
                recherches=st.mean(s["recherches"] for s in sel), duree=st.mean(s["duree_s"] for s in sel),
                cout=st.mean(s["cout_usd"] for s in sel), longueur=st.mean(s["caracteres"] for s in ab) if ab else 0)


def cellules(lignes, bras, cle, aboutie_seule):
    """Moyenne par cellule question × modèle (essais en erreur API exclus)."""
    out = {}
    for q in {l["question"] for l in lignes}:
        for m in {l["modele"] for l in lignes}:
            v = [l[cle] for l in lignes if l["question"] == q and l["modele"] == m and l["bras"] == bras
                 and not l["erreur_api"] and (l["aboutie"] or not aboutie_seule)]
            out[(q, m)] = st.mean(v) if v else None
    return out


def bootstrap_moyenne(lignes, a, b, cle, aboutie_seule, rng):
    A, B = cellules(lignes, a, cle, aboutie_seule), cellules(lignes, b, cle, aboutie_seule)
    modeles = sorted({m for _, m in A})
    ecarts = {q: [A[(q, m)] - B[(q, m)] for m in modeles if A[(q, m)] is not None and B[(q, m)] is not None]
              for q in sorted({q for q, _ in A})}
    qs = [q for q in ecarts if ecarts[q]]
    est = st.mean([d for q in qs for d in ecarts[q]])
    tir = sorted(st.mean([d for q in [rng.choice(qs) for _ in qs] for d in ecarts[q]]) for _ in range(TIRAGES))
    return est, tir[int(0.025 * TIRAGES)], tir[int(0.975 * TIRAGES) - 1]


def bootstrap_taux(lignes, a, b, cle, rng):
    def comptes(bras):
        c = {}
        for l in lignes:
            if l["bras"] == bras and l["aboutie"]:
                k = (l["question"], l["modele"]); n, L = c.get(k, (0, 0))
                c[k] = (n + l[cle], L + l["liens_cites"])
        return c
    A, B = comptes(a), comptes(b)
    qs = sorted({q for q, _ in list(A) + list(B)})
    def taux(ech, C):
        n = sum(C.get((q, m), (0, 0))[0] for q in ech for m in {mm for _, mm in C})
        L = sum(C.get((q, m), (0, 0))[1] for q in ech for m in {mm for _, mm in C})
        return 100 * n / L if L else 0.0
    est = taux(qs, A) - taux(qs, B)
    tir = []
    for _ in range(TIRAGES):
        ech = [rng.choice(qs) for _ in qs]
        tir.append(taux(ech, A) - taux(ech, B))
    tir.sort()
    return est, tir[int(0.025 * TIRAGES)], tir[int(0.975 * TIRAGES) - 1]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--donnees", required=True, help="dossier de la série (contient _journal_api_mistral.csv)")
    args = p.parse_args()
    ici = os.path.dirname(os.path.abspath(__file__))
    lignes = charger(args.donnees)

    with open(os.path.join(ici, "donnees_par_essai.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0].keys()), delimiter=";")
        w.writeheader(); w.writerows(sorted(lignes, key=lambda l: (l["question"], l["bras"], l["modele"], l["fichier"])))

    rng = random.Random(GRAINE)
    out = ["# Résultats du niveau 1 (indicateurs automatiques)", "",
           f"Source : `{os.path.relpath(args.donnees, ici)}` ; {len(lignes)} essais finaux ; graine {GRAINE} ; {TIRAGES} tirages bootstrap.",
           "Généré par `calcul_niveau1.py` ; définitions dans `methode_niveau1.md`.", "",
           "## Par bras et par modèle", "",
           "| Bras | Modèle | Essais | Erreurs API | Abouties | Sources / réponse | Réponses sourcées | Liens cités | Hors résultats | Morts | Pages ouvertes | Recherches / essai | Durée / essai | Coût / essai | Longueur |",
           "|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|"]
    modeles = sorted({l["modele"] for l in lignes})
    for b in ORDRE:
        for m in modeles + ["Tous"]:
            s = resume([l for l in lignes if l["bras"] == b and (m == "Tous" or l["modele"] == m)])
            out.append(f"| {b} | {m} | {s['n']} | {s['erreurs']} | {s['aboutie']:.0f} % | {s['sources']:.1f} | {s['sourcees']:.0f} % | {s['liens']} | "
                       f"{s['hors']:.1f} % | {s['morts']:.1f} % | {s['ouvertes']:.0f} % | {s['recherches']:.1f} | {s['duree']:.0f} s | {s['cout']:.3f} $ | {s['longueur']:.0f} |")
    paires = [("Placebo", "Sans cadre"), ("Fact-checking seul", "Placebo"), ("Cadre complet", "Placebo"), ("Cadre complet", "Fact-checking seul")]
    out += ["", "## Écarts entre bras (IC 95 % par bootstrap sur les questions)", "",
            "Unité : cellule question × modèle (moyenne des répétitions). Les essais en erreur API sont exclus.", "",
            "| Indicateur | Comparaison | Écart | IC 95 % |", "|:--|:--|--:|:--|"]
    for cle, lab, ab in [("aboutie", "Réponse aboutie (part)", False), ("liens_cites", "Sources par réponse aboutie", True),
                         ("recherches", "Recherches par essai", False), ("duree_s", "Durée par essai (s)", False),
                         ("cout_usd", "Coût par essai ($)", False), ("caracteres", "Longueur (caractères)", True)]:
        for a, b in paires:
            e, lo, hi = bootstrap_moyenne(lignes, a, b, cle, ab, rng)
            out.append(f"| {lab} | {a} − {b} | {e:+.3f} | [{lo:+.3f} ; {hi:+.3f}] |")
    for cle, lab in [("liens_hors_resultats", "Liens hors résultats (points de %)"), ("liens_morts", "Liens morts (points de %)"),
                     ("liens_pages_ouvertes", "Pages ouvertes (points de %)")]:
        for a, b in paires[1:]:
            e, lo, hi = bootstrap_taux(lignes, a, b, cle, rng)
            out.append(f"| {lab} | {a} − {b} | {e:+.2f} | [{lo:+.2f} ; {hi:+.2f}] |")
    open(os.path.join(ici, "resultats_niveau1.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
