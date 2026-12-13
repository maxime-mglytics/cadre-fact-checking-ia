# Plan d'analyse du test A : figé le 26/11/2026, avant la collecte

Les hypothèses, les indicateurs, les seuils et les calculs ci-dessous sont fixés avant le premier essai. Toute analyse qui n'y figure pas sera présentée comme **exploratoire**. Toute modification se consigne au § 7, avec sa date et sa raison.

## 1. Données retenues

- Essais finaux du journal `Tests_serie_A_ablation/_journal_api_mistral.csv` : la dernière tentative de chaque essai. Les fichiers `…_tentativeN_vide.json` et `…_tentativeN_erreur.json` ne comptent pas.
- **Erreur API** : comptée dans le tableau descriptif, exclue des écarts entre bras (comme en 2026-11).
- **Réponse aboutie** : `fin = ok` et plus de 1 000 caractères. Les taux de liens et le test B ne portent que sur les réponses abouties.
- Aucun essai n'est relancé, remplacé ou retiré après coup, hors la relance automatique d'une réponse vide prévue par le banc.

## 2. Indicateurs

**Principaux** (ce sur quoi portent les hypothèses) :

| Indicateur | Définition | Sens favorable |
|:--|:--|:--|
| Liens hors résultats | Part des liens cités absents des sorties d'outil reçues par le modèle (colonne `liens_hors_resultats`, définition stricte du banc v3) | Bas |
| Pages ouvertes | Part des liens cités dont la page a été ouverte (appel `web_search` avec `url`) | Haut |
| Coût par essai | Jetons (estimation du banc) + recherches web × 0,03 $ (tarif Mistral), erreurs API exclues | Bas |
| Durée par essai | Mesure du banc | Bas |

**Secondaires** (rapportés, sans décision) : réponses abouties, sources par réponse, liens morts, recherches par essai, longueur ; liens hors résultats selon la définition v2 (`liens_hors_resultats_def_v2`, pour la comparaison avec 2026-11) ; test B : part des affirmations sourcées dont une source a été ouverte (rattachement « phrase » et « bloc ») et complétude du tableau d'audit (R+ et FC).

Le coût utilisé pour H1 et H4 est le coût complet (jetons + recherches) : sur les essais de novembre 2026, les recherches web représentaient plus de 90 % de la facture, et un coût limité aux jetons aurait favorisé à tort un bras qui recherche autant mais écrit moins. Le coût des jetons seul est rapporté à titre secondaire (calcul sans `--prix-recherche`).

## 3. Méthode statistique

Identique au niveau 1 de l'évaluation 2026-11 :
- unité : la cellule question × modèle (moyenne des répétitions) ; pour les taux de liens, taux poolé sur la cellule ;
- comparaison appariée, cellule par cellule ;
- IC 95 % par bootstrap sur les 12 questions (4 000 tirages, graine 20261125).

Part du gain (H1) : (X − P1) / (FC − P1), calculée sur les taux poolés ; IC par le même bootstrap (les tirages où FC − P1 = 0 sont écartés). Rapport de coût : coût moyen par essai de X / coût moyen par essai de FC.

## 4. Hypothèses et critères de décision

Pour chaque hypothèse, le résultat est classé en **vérifiée** (le critère tient sur l'estimation et sur l'intervalle), **compatible** (le critère tient sur l'estimation, mais l'intervalle ne permet pas de conclure) ou **non vérifiée** (le critère ne tient pas sur l'estimation).

### H1 : quelques règles suffisent

R obtient au moins 80 % du gain de FC sur P1, pour au plus la moitié du coût.

| Critère | Seuil sur l'estimation | Condition pour « vérifiée » |
|:--|:--|:--|
| Part du gain, liens hors résultats | ≥ 0,80 | Borne basse de l'IC ≥ 0,50 |
| Part du gain, pages ouvertes | ≥ 0,80 | Borne basse de l'IC ≥ 0,50 |
| Rapport de coût R / FC | ≤ 0,50 | Borne haute de l'IC ≤ 0,50 |

Si l'écart FC − P1 sur un indicateur n'est pas net (IC qui contient 0), la part du gain correspondante n'est pas interprétable : H1 est alors déclarée **non testable** sur cet indicateur.

### H2 : la longueur seule ne fait rien

P2 ne fait pas mieux que P1.

- **Non vérifiée** si l'IC 95 % de P2 − P1 exclut 0 dans le sens favorable à P2, sur les liens hors résultats (P2 plus bas) ou sur les pages ouvertes (P2 plus haut).
- **Vérifiée** dans le cas contraire. La conclusion est alors « pas d'effet de la longueur détecté », pas « aucun effet ».
- Les sources par réponse et les recherches par essai sont rapportées à titre secondaire.

### H4 : le cadre réduit avec socle vaut le cadre complet, pour moins cher

R+ fait au moins aussi bien que FC sur ce que le banc mesure, pour un coût et une durée nettement inférieurs. C'est un test de non-infériorité, avec des marges fixées ici :

| Critère | Marge de non-infériorité ou seuil | Condition pour « vérifiée » |
|:--|:--|:--|
| Liens hors résultats : R+ − FC | + 1,0 point | Borne haute de l'IC ≤ + 1,0 point |
| Pages ouvertes : R+ − FC | − 5 points | Borne basse de l'IC ≥ − 5 points |
| Rapport de coût R+ / FC | ≤ 0,70 | Borne haute de l'IC ≤ 0,70 |
| Durée : R+ − FC | < 0 | Borne haute de l'IC < 0 |
| Couverture des faits clés (niveau 2, si réalisé) | − 3 points | Borne basse de l'IC ≥ − 3 points |

La couverture relève du niveau 2 (les 12 grilles de 2026-11, déjà figées, s'appliquent). Le niveau 2 n'est pas planifié à ce stade : tant qu'il n'est pas fait, H4 est conclue sur le seul niveau 1, et le dit.

H3 relève du test C (questions difficiles) et n'est pas testée ici.

## 5. Calculs

Depuis `Evaluation_comparative_2026-12/02_niveau1_indicateurs_automatiques/` :

```
python calcul_niveau1_v3.py --donnees ../../Tests_serie_A_ablation --sortie test_A --bras-test-a --prix-recherche 0.03 --gains "R:P1:FC" "R+:P1:FC"
python calcul_niveau1_v3.py --donnees ../../Tests_serie_A_ablation --sortie test_A_cout_jetons --bras-test-a --gains "R:P1:FC" "R+:P1:FC"
python ouverture_par_affirmation.py --donnees ../../Tests_serie_A_ablation --sortie test_B_test_A --bras-test-a
```

Comparaisons calculées (`--bras-test-a`) : P2 − P1, R − P1, R+ − P1, FC − P1, R − FC, R+ − FC, FC − P2. Le script `calcul_niveau1_v3.py` sera relu et, si besoin, complété (par exemple pour le rapport de coût R+ / FC sans part du gain) **avant** la lecture des résultats ; tout complément est consigné au § 7.

## 6. Limites connues avant la collecte

- 12 questions déjà utilisées en 2026-11 et choisies par l'auteur : effet plafond probable sur l'exactitude (non mesurée ici).
- 3 répétitions : cellules fragiles quand Large 4 échoue souvent (sans cadre en 2026-11 ; à vérifier ici pour P1 et P2).
- Les règles de R et R+ ont été écrites par un Claude, en connaissant les résultats de 2026-11 : R est construit pour améliorer les indicateurs mesurés. Une réussite de R montre que ces règles suffisent pour ces indicateurs, pas qu'elles suffisent à la qualité d'une réponse.
- Les parts du gain sont des rapports de petites différences : leurs intervalles seront larges.
- Le texte de P2 (céramique) est un choix parmi d'autres textes neutres possibles.

## 7. Modifications après le gel

(Aucune à la date du gel.)
