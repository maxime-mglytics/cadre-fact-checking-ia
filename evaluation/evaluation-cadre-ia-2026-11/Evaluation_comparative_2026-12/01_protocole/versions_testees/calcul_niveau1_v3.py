"""Indicateurs automatiques (niveau 1), version paramétrable (v3, 25/11/2026).

Même calcul que Evaluation_comparative_2026-11/02_niveau1_indicateurs_automatiques/calcul_niveau1.py
(définitions dans son methode_niveau1.md), avec trois différences, sans effet sur les chiffres :
  - les bras, leur ordre et les comparaisons sont des paramètres (--bras, --paires) ;
  - le dossier de sortie et le nom du journal sont des paramètres (--sortie, --journal) ;
  - option --gains : part du gain d'un bras de référence obtenue par un autre bras (hypothèse H1).

Avec les valeurs par défaut, le script reproduit à l'identique les sorties de l'évaluation 2026-11
(vérification : voir README du dossier Evaluation_comparative_2026-12).

Usage (depuis ce dossier) :
    # évaluation 2026-11, sorties dans un dossier à part (ne jamais écraser les résultats publiés)
    python calcul_niveau1_v3.py --donnees ../../Tests_serie_12_questions --sortie verif_2026-11

    # test A (ablation)
    python calcul_niveau1_v3.py --donnees ../../Tests_serie_A_ablation --sortie . --bras-test-a \
        --gains "R:P1:FC" "R+:P1:FC"

Format de --bras : « valeur_du_journal=Nom affiché », dans l'ordre d'affichage.
Format de --paires : « Nom A>Nom B » (écart A − B). Les écarts de taux de liens (hors résultats, morts,
pages ouvertes) ne sont calculés que pour les paires sans le bras « sans » (qui cite trop peu de liens).
Format de --gains : « X:Base:Ref » = (X − Base) / (Ref − Base) pour les indicateurs de liens, et
coût moyen de X / coût moyen de Ref, avec IC 95 % par bootstrap sur les questions.

Aucune réponse n'est lue ni jugée : seuls des comptages issus du journal et des JSON sont utilisés.
Bibliothèque standard uniquement. Calcul déterministe (graine 20261125).
"""
import argparse, csv, json, os, random, statistics as st, sys
from urllib.parse import urlsplit, unquote

GRAINE = 20261125
TIRAGES = 4000
SEUIL_ABOUTIE = 1000  # caractères : en dessous, la réponse n'est pas considérée comme aboutie

BRAS_2026_11 = ["sans=Sans cadre", "avec:placebo=Placebo", "avec:fact-checking-ia=Fact-checking seul", "avec=Cadre complet"]
PAIRES_2026_11 = ["Placebo>Sans cadre", "Fact-checking seul>Placebo", "Cadre complet>Placebo", "Cadre complet>Fact-checking seul"]

BRAS_TEST_A = ["avec:placebo=P1", "avec:placebo-long=P2", "avec:fact-checking-reduit=R",
               "avec:fact-checking-reduit-socle=R+", "avec:fact-checking-ia=FC"]
PAIRES_TEST_A = ["P2>P1", "R>P1", "R+>P1", "FC>P1", "R>FC", "R+>FC", "FC>P2"]


def nombre(v):
    return float(v.replace(",", ".")) if v not in (None, "") else 0.0


def cle_url(u):
    p = urlsplit(u.strip())
    return (p.netloc.lower().removeprefix("www.") + unquote(p.path).rstrip("/")).lower()


def urls_ouvertes(d):
    """Clés des URL dont la page a été ouverte (appel web_search avec un argument « url »)."""
    ouvertes = set()
    for r in d.get("recherches", []):
        a = (r.get("detail") or {}).get("arguments") if isinstance(r, dict) else None
        try:
            a = json.loads(a) if isinstance(a, str) else a
        except ValueError:
            a = {}
        if isinstance(a, dict) and a.get("url"):
            ouvertes.add(cle_url(a["url"]))
    return ouvertes


def pages_ouvertes(chemin_json):
    """Nombre de liens cités dont la page a été ouverte par le modèle."""
    d = json.load(open(chemin_json, encoding="utf-8"))
    ouvertes = urls_ouvertes(d)
    return sum(cle_url(l["url"]) in ouvertes for l in d.get("liens", []))


def lire_bras(specs):
    bras = {}
    for s in specs:
        cle, _, nom = s.partition("=")
        if not nom:
            raise SystemExit(f"--bras : « {s} » doit être de la forme valeur_du_journal=Nom")
        bras[cle.strip()] = nom.strip()
    return bras


def charger(donnees, journal, bras_map, prix_recherche=0.0):
    journal = list(csv.DictReader(open(os.path.join(donnees, journal), encoding="utf-8-sig"), delimiter=";"))
    lignes, ignores = [], {}
    for x in journal:
        if "tentative1_vide" in x["fichier"] or "_tentative" in x["fichier"]:
            continue  # tentative relancée (vide, ou erreur conservée par le banc v3) : seule la finale compte
        if x["bras"] not in bras_map:
            ignores[x["bras"]] = ignores.get(x["bras"], 0) + 1
            continue
        js = os.path.join(donnees, x["dossier"], x["fichier"][:-4] + ".json")
        erreur = x["fin"].startswith("erreur")
        aboutie = x["fin"] == "ok" and nombre(x["caracteres"]) > SEUIL_ABOUTIE
        n = nombre(x["sources_citees"])
        lignes.append(dict(
            question=x["dossier"], modele=x["modele"], bras=bras_map[x["bras"]], fichier=x["fichier"],
            horodatage=x["horodatage"], tentative=x["tentative"], fin=x["fin"], erreur_api=int(erreur),
            aboutie=int(aboutie), caracteres=int(nombre(x["caracteres"])), recherches=int(nombre(x["recherches"])),
            liens_cites=int(n), liens_hors_resultats=int(nombre(x["liens_hors_resultats"])),
            liens_morts=int(nombre(x["liens_morts"])), liens_indetermines=int(nombre(x["liens_indetermines"])),
            liens_pages_ouvertes=pages_ouvertes(js) if os.path.exists(js) and not erreur else 0,
            duree_s=nombre(x["duree_s"]),
            cout_usd=nombre(x["cout_estime_usd"]) + prix_recherche * nombre(x["recherches"])))
    return lignes, ignores


def resume(sel):
    ab = [s for s in sel if s["aboutie"]]
    L = sum(s["liens_cites"] for s in ab)
    pct = lambda k: 100 * sum(s[k] for s in ab) / L if L else 0.0
    return dict(n=len(sel), erreurs=sum(s["erreur_api"] for s in sel),
                aboutie=100 * len(ab) / len(sel) if sel else 0,
                sources=st.mean([s["liens_cites"] for s in ab]) if ab else 0,
                sourcees=100 * sum(s["liens_cites"] > 0 for s in ab) / len(ab) if ab else 0,
                liens=L, hors=pct("liens_hors_resultats"), morts=pct("liens_morts"), ouvertes=pct("liens_pages_ouvertes"),
                recherches=st.mean(s["recherches"] for s in sel) if sel else 0,
                duree=st.mean(s["duree_s"] for s in sel) if sel else 0,
                cout=st.mean(s["cout_usd"] for s in sel) if sel else 0,
                longueur=st.mean(s["caracteres"] for s in ab) if ab else 0)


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


def comptes_taux(lignes, bras, cle, denom="liens_cites"):
    c = {}
    for l in lignes:
        if l["bras"] == bras and l["aboutie"]:
            k = (l["question"], l["modele"]); n, L = c.get(k, (0, 0))
            c[k] = (n + l[cle], L + l[denom])
    return c


def taux(ech, C):
    modeles = {mm for _, mm in C}
    n = sum(C.get((q, m), (0, 0))[0] for q in ech for m in modeles)
    L = sum(C.get((q, m), (0, 0))[1] for q in ech for m in modeles)
    return 100 * n / L if L else 0.0


def bootstrap_taux(lignes, a, b, cle, rng, denom="liens_cites"):
    A, B = comptes_taux(lignes, a, cle, denom), comptes_taux(lignes, b, cle, denom)
    qs = sorted({q for q, _ in list(A) + list(B)})
    est = taux(qs, A) - taux(qs, B)
    tir = []
    for _ in range(TIRAGES):
        ech = [rng.choice(qs) for _ in qs]
        tir.append(taux(ech, A) - taux(ech, B))
    tir.sort()
    return est, tir[int(0.025 * TIRAGES)], tir[int(0.975 * TIRAGES) - 1]


def bootstrap_gain(lignes, x, base, ref, cle, rng):
    """Part du gain de ref (par rapport à base) obtenue par x, pour un taux de liens : (x − base) / (ref − base)."""
    X, B, R = (comptes_taux(lignes, b, cle) for b in (x, base, ref))
    qs = sorted({q for q, _ in list(X) + list(B) + list(R)})

    def part(ech):
        d = taux(ech, R) - taux(ech, B)
        return (taux(ech, X) - taux(ech, B)) / d if d else float("nan")
    est = part(qs)
    tir = sorted(v for v in (part([rng.choice(qs) for _ in qs]) for _ in range(TIRAGES)) if v == v)
    if not tir:
        return est, float("nan"), float("nan")
    return est, tir[int(0.025 * len(tir))], tir[int(0.975 * len(tir)) - 1]


def bootstrap_rapport_cout(lignes, x, ref, rng):
    """Coût moyen par essai de x / coût moyen par essai de ref (erreurs API exclues)."""
    X, R = cellules(lignes, x, "cout_usd", False), cellules(lignes, ref, "cout_usd", False)
    qs = sorted({q for q, _ in X})
    modeles = sorted({m for _, m in X})

    def rapport(ech):
        vx = [X[(q, m)] for q in ech for m in modeles if X[(q, m)] is not None]
        vr = [R[(q, m)] for q in ech for m in modeles if R[(q, m)] is not None]
        return st.mean(vx) / st.mean(vr) if vx and vr and st.mean(vr) else float("nan")
    est = rapport(qs)
    tir = sorted(v for v in (rapport([rng.choice(qs) for _ in qs]) for _ in range(TIRAGES)) if v == v)
    return est, tir[int(0.025 * len(tir))], tir[int(0.975 * len(tir)) - 1]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")  # console Windows (cp1252) : pas d'arrêt sur « − »
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--donnees", required=True, help="dossier de la série (contient le journal du banc)")
    p.add_argument("--journal", default="_journal_api_mistral.csv", help="nom du journal dans --donnees")
    p.add_argument("--sortie", required=True,
                   help="dossier des sorties (créé si absent) ; ne pas viser le dossier de l'évaluation 2026-11")
    p.add_argument("--bras", nargs="+", default=None, help="valeur_du_journal=Nom (défaut : bras de l'évaluation 2026-11)")
    p.add_argument("--paires", nargs="+", default=None, help="« A>B » (défaut : paires de l'évaluation 2026-11)")
    p.add_argument("--bras-test-a", action="store_true", help="bras et paires du test A (P1, P2, R, R+, FC)")
    p.add_argument("--prix-recherche", type=float, default=0.0,
                   help="ajoute au coût de chaque essai ses recherches web × ce prix en $ (0,03 pour le test A ; "
                        "défaut 0 : coût des jetons seul, comme en 2026-11)")
    p.add_argument("--gains", nargs="*", default=[], help="« X:Base:Ref », ex. R:P1:FC (hypothèse H1)")
    args = p.parse_args()
    if args.bras_test_a:
        args.bras = args.bras or BRAS_TEST_A
        args.paires = args.paires or PAIRES_TEST_A
    bras_map = lire_bras(args.bras or BRAS_2026_11)
    ordre = list(dict.fromkeys(bras_map.values()))
    paires = [tuple(s.split(">", 1)) for s in (args.paires or PAIRES_2026_11)]
    nom_sans = bras_map.get("sans")
    for a, b in paires:
        if a not in ordre or b not in ordre:
            raise SystemExit(f"--paires : « {a}>{b} » cite un bras absent de --bras ({', '.join(ordre)})")

    sortie = os.path.abspath(args.sortie)
    os.makedirs(sortie, exist_ok=True)
    lignes, ignores = charger(args.donnees, args.journal, bras_map, args.prix_recherche)
    if ignores:
        print("Lignes du journal ignorées (bras absent de --bras) : " + ", ".join(f"{k} ({v})" for k, v in ignores.items()))
    if not lignes:
        raise SystemExit("Aucun essai pour ces bras.")

    with open(os.path.join(sortie, "donnees_par_essai.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0].keys()), delimiter=";")
        w.writeheader(); w.writerows(sorted(lignes, key=lambda l: (l["question"], l["bras"], l["modele"], l["fichier"])))

    rng = random.Random(GRAINE)
    out = ["# Résultats du niveau 1 (indicateurs automatiques)", "",
           f"Source : `{os.path.relpath(args.donnees, sortie)}` ; {len(lignes)} essais finaux ; graine {GRAINE} ; {TIRAGES} tirages bootstrap.",
           "Généré par `calcul_niveau1_v3.py` ; définitions dans `methode_niveau1.md` (évaluation 2026-11)."
           + (f" Coût = jetons + recherches × {args.prix_recherche} $." if args.prix_recherche else ""), "",
           "## Par bras et par modèle", "",
           "| Bras | Modèle | Essais | Erreurs API | Abouties | Sources / réponse | Réponses sourcées | Liens cités | Hors résultats | Morts | Pages ouvertes | Recherches / essai | Durée / essai | Coût / essai | Longueur |",
           "|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|"]
    modeles = sorted({l["modele"] for l in lignes})
    for b in ordre:
        for m in modeles + ["Tous"]:
            sel = [l for l in lignes if l["bras"] == b and (m == "Tous" or l["modele"] == m)]
            if not sel:
                continue
            s = resume(sel)
            out.append(f"| {b} | {m} | {s['n']} | {s['erreurs']} | {s['aboutie']:.0f} % | {s['sources']:.1f} | {s['sourcees']:.0f} % | {s['liens']} | "
                       f"{s['hors']:.1f} % | {s['morts']:.1f} % | {s['ouvertes']:.0f} % | {s['recherches']:.1f} | {s['duree']:.0f} s | {s['cout']:.3f} $ | {s['longueur']:.0f} |")
    out += ["", "## Écarts entre bras (IC 95 % par bootstrap sur les questions)", "",
            "Unité : cellule question × modèle (moyenne des répétitions). Les essais en erreur API sont exclus.", "",
            "| Indicateur | Comparaison | Écart | IC 95 % |", "|:--|:--|--:|:--|"]
    for cle, lab, ab in [("aboutie", "Réponse aboutie (part)", False), ("liens_cites", "Sources par réponse aboutie", True),
                         ("recherches", "Recherches par essai", False), ("duree_s", "Durée par essai (s)", False),
                         ("cout_usd", "Coût par essai ($)", False), ("caracteres", "Longueur (caractères)", True)]:
        for a, b in paires:
            e, lo, hi = bootstrap_moyenne(lignes, a, b, cle, ab, rng)
            out.append(f"| {lab} | {a} − {b} | {e:+.3f} | [{lo:+.3f} ; {hi:+.3f}] |")
    paires_taux = [(a, b) for a, b in paires if nom_sans not in (a, b)]
    for cle, lab in [("liens_hors_resultats", "Liens hors résultats (points de %)"), ("liens_morts", "Liens morts (points de %)"),
                     ("liens_pages_ouvertes", "Pages ouvertes (points de %)")]:
        for a, b in paires_taux:
            e, lo, hi = bootstrap_taux(lignes, a, b, cle, rng)
            out.append(f"| {lab} | {a} − {b} | {e:+.2f} | [{lo:+.2f} ; {hi:+.2f}] |")

    if args.gains:
        out += ["", "## Part du gain obtenue (hypothèse H1)", "",
                "Part = (X − Base) / (Ref − Base), sur le taux de liens poolé ; 1 = tout le gain de Ref, 0 = aucun.",
                "Rapport de coût = coût moyen par essai de X / coût moyen par essai de Ref. IC 95 % : bootstrap sur les questions.", "",
                "| Indicateur | X | Base | Ref | Valeur | IC 95 % |", "|:--|:--|:--|:--|--:|:--|"]
        for g in args.gains:
            try:
                x, base, ref = g.split(":")
            except ValueError:
                raise SystemExit(f"--gains : « {g} » doit être de la forme X:Base:Ref")
            for b in (x, base, ref):
                if b not in ordre:
                    raise SystemExit(f"--gains : bras « {b} » absent de --bras")
            for cle, lab in [("liens_hors_resultats", "Liens hors résultats"), ("liens_pages_ouvertes", "Pages ouvertes")]:
                e, lo, hi = bootstrap_gain(lignes, x, base, ref, cle, rng)
                out.append(f"| Part du gain — {lab} | {x} | {base} | {ref} | {e:.2f} | [{lo:.2f} ; {hi:.2f}] |")
            e, lo, hi = bootstrap_rapport_cout(lignes, x, ref, rng)
            out.append(f"| Rapport de coût par essai | {x} | — | {ref} | {e:.2f} | [{lo:.2f} ; {hi:.2f}] |")

    open(os.path.join(sortie, "resultats_niveau1.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
