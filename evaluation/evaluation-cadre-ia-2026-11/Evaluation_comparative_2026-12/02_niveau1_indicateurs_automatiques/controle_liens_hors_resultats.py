"""Contrôle de l'indicateur « liens hors résultats » du banc v2 (évaluation 2026-11).

Constat (25/11/2026) : le banc v2 tient pour « vue par le modèle » toute URL présente dans les sorties
de l'API, y compris dans les messages du modèle lui-même (texte et réflexion). Une URL que le modèle
écrit dans sa réflexion puis cite compte donc comme « dans les résultats ». La définition de la
méthode (methode_niveau1.md) vise les seuls résultats renvoyés au modèle.

Ce script recalcule l'indicateur avec la définition stricte : URL citée absente des sorties d'outil
(résultats web_search, pages ouvertes) et des références renvoyées par l'API. Les entrées d'outil sont
conservées en entier dans les JSON, ce qui rend le recalcul possible sans appel à l'API.

Le résultat est une borne haute de la correction : la réflexion du modèle n'étant pas conservée, on ne
peut pas vérifier une à une les URL concernées.

Usage (depuis ce dossier) :
    python controle_liens_hors_resultats.py --donnees ../../Tests_serie_12_questions
"""
import argparse, collections, csv, importlib.util, json, os, sys

BRAS = {"sans": "Sans cadre", "avec:placebo": "Placebo", "avec:fact-checking-ia": "Fact-checking seul", "avec": "Cadre complet"}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    ici = os.path.dirname(os.path.abspath(__file__))
    p = argparse.ArgumentParser()
    p.add_argument("--donnees", required=True)
    p.add_argument("--banc", default=os.path.join(ici, "..", "..", "_outils", "lancer_tests_mistral_v3.py"),
                   help="banc v3, dont la fonction analyser() applique la définition stricte")
    a = p.parse_args()
    spec = importlib.util.spec_from_file_location("banc_v3", a.banc)
    v3 = importlib.util.module_from_spec(spec); sys.modules["banc_v3"] = v3; spec.loader.exec_module(v3)

    L, H2, H3 = collections.Counter(), collections.Counter(), collections.Counter()
    for x in csv.DictReader(open(os.path.join(a.donnees, "_journal_api_mistral.csv"), encoding="utf-8-sig"), delimiter=";"):
        if "_tentative" in x["fichier"] or x["fin"] != "ok" or float(x["caracteres"] or 0) <= 1000 or x["bras"] not in BRAS:
            continue  # réponses abouties, comme au niveau 1
        d = json.load(open(os.path.join(a.donnees, x["dossier"], x["fichier"][:-4] + ".json"), encoding="utf-8"))
        vues = v3.analyser({"outputs": d["outputs_bruts"], "usage": {}}, x["modele"])["urls_vues"]
        for l in d["liens"]:
            b = BRAS[x["bras"]]
            L[b] += 1
            H2[b] += not l["dans_resultats"]
            H3[b] += v3.cle_url(l["url"]) not in vues
    print("| Bras | Liens cités | Hors résultats, banc v2 | Hors résultats, définition stricte |")
    print("|:--|--:|--:|--:|")
    for b in BRAS.values():
        print(f"| {b} | {L[b]} | {H2[b]} ({100 * H2[b] / L[b]:.1f} %) | {H3[b]} ({100 * H3[b] / L[b]:.1f} %) |")


if __name__ == "__main__":
    main()
