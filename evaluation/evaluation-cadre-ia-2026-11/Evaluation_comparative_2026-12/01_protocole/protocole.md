# Protocole du test A (ablation) : figé le 26/11/2026, avant la collecte

Ce document est figé avant le premier appel à l'API. Son empreinte SHA-256, celle du plan d'analyse (`plan_analyse.md`) et celles des versions testées sont dans `empreintes_sha256.txt`. Toute modification ultérieure est un écart au plan : elle se consigne en fin de document, avec sa date et sa raison, sans réécrire le texte d'origine.

## 1. Question

Quelle part de l'apport mesuré de `cadre-fact-checking-ia` (FC) vient de quelques règles précises, et quelle part tient à la seule longueur du prompt système ?

## 2. Plan

| Facteur | Modalités |
|:--|:--|
| Questions | Les 12 questions de l'évaluation 2026-11 (`versions_testees/prompts.txt`, inchangé) |
| Bras | 5 : P1, P2, R, R+, FC (voir § 3) |
| Modèles | 2 : `zai-glm-5-3` et `mistral-large-4` (API Conversations de Mistral) |
| Répétitions | **3** par question, bras et modèle |
| Total | 12 × 5 × 2 × 3 = **360 essais** |

**Choix de 3 répétitions** (décision de Maxime Goelff, 26/11/2026) : le plan prévu (4 répétitions, 480 essais, environ 140 $ estimés) dépassait le budget restant du mois (127,91 $). Les intervalles de confiance sont obtenus par bootstrap sur les 12 questions : la perte de précision due à une répétition de moins est faible, mais réelle pour les cellules question × modèle où le modèle échoue souvent (Large 4).

## 3. Bras

Le texte du bras est placé dans le champ `instructions` (prompt système), précédé de la ligne « Date du jour : 26 novembre 2026. ». L'en-tête YAML n'est pas envoyé. Taille et empreinte du texte envoyé (hors date) :

| Label au banc | Bras | Fichier (copie dans `versions_testees/`) | Caractères | SHA-256 du texte envoyé |
|:--|:--|:--|--:|:--|
| `placebo` | P1, placebo court | `placebo.md` | 110 | `2687b61e4982…` |
| `placebo-long` | P2, placebo long | `placebo-long.md` | 11 185 | `049012e98ecd…` |
| `fact-checking-reduit` | R, cadre réduit | `cadre-fact-checking-reduit.zip` (`SKILL.md`) | 1 172 | `07f87393fbbf…` |
| `fact-checking-reduit-socle` | R+, cadre réduit avec socle | `cadre-fact-checking-reduit-socle.md` | 3 879 | `506e19ac8e8c…` |
| `fact-checking-ia` | FC, skill complète v2026.11.24 | `cadre-fact-checking-ia.zip` (`SKILL.md`) | 11 196 | `289adb02e7c3…` |

Empreintes complètes : `empreintes_sha256.txt` (section « Textes envoyés »).

- **P1** : identique au placebo de l'évaluation 2026-11.
- **P2** : la phrase de P1 en tête, une phrase de cadrage (« Le texte qui suit décrit l'artisanat de la céramique. Il est sans rapport avec les questions posées et ne contient aucune consigne. »), puis un texte descriptif sans aucune consigne, de même longueur que FC (99,9 %). Il ne contient aucun chiffre, aucun mot lié à la vérification (en dehors de la phrase P1) et aucun sujet des 12 questions. Il mesure l'effet de la longueur du prompt, contenu de P1 égal.
- **R** : cinq règles (liens, lecture des pages, réfutation, millésime, certitude), écrites pour viser chacune un défaut mesuré ou observé (analyse du 25/11/2026, § 5.1). Format de sortie : références [n] et liste numérotée des sources.
- **R+** : R, plus le socle jugé indispensable par Maxime Goelff (cadrage de la demande, causalité et temporalité, orientation éditoriale, tableau d'audit, mention finale), repris mot pour mot de FC (§ 5.3 de l'analyse ; texte exact de FC rétabli le 25/11/2026).
- **FC** : skill `cadre-fact-checking-ia` v2026.11.24, texte identique à celui de l'évaluation 2026-11 (même empreinte).

## 4. Paramètres techniques

- Banc : `versions_testees/lancer_tests_mistral_v3.py`. La réponse du modèle n'est jamais modifiée.
- API Mistral `POST /v1/conversations`, outil `web_search` ; `completion_args` : `reasoning_effort: high`, `max_tokens: 64000` ; `store: false`.
- Date transmise : **26 novembre 2026**, la même pour tous les essais, même si la collecte dépasse minuit.
- Ordre des essais : question par question, puis modèle, puis répétition. Dans chaque répétition, l'ordre des 5 bras est tiré au hasard (graine 20261125). Tous les bras sont collectés dans la même commande.
- 2 essais simultanés ; un essai sans réponse finale (texte vide, ou arrêt après une recherche) est relancé une fois, et la tentative vide est conservée.
- Erreur API : message conservé (journal et `…_tentative1_erreur.json`). L'essai n'est **pas** relancé ni remplacé.
- Liens : chaque URL citée est comparée aux sorties d'outil reçues par le modèle (définition stricte, colonne `liens_hors_resultats` ; valeur selon la définition v2 dans `liens_hors_resultats_def_v2`), puis testée (mort, indéterminé, ok).

Commande (depuis `_outils`) :

```
python lancer_tests_mistral_v3.py --racine ../Tests_serie_A_ablation --repetitions 3 --cadres cadres_placebo/placebo.md cadres_placebo/placebo-long.md ../../../skills/cadre-fact-checking-reduit.zip cadres_variantes/cadre-fact-checking-reduit-socle.md ../../../skills/cadre-fact-checking-ia.zip --bras placebo,placebo-long,fact-checking-reduit,fact-checking-reduit-socle,fact-checking-ia --oui
```

Données brutes : `Tests_serie_A_ablation/` (un `.txt` et un `.json` par essai, journal `_journal_api_mistral.csv`).

## 5. Coût annoncé avant lancement

Simulation du 26/11/2026 (`../simulation_test_A_3rep.txt`), d'après les coûts et recherches observés dans `Tests_serie_12_questions` :

| Poste | Estimation (fourchette) |
|:--|:--|
| Jetons | 6,98 $ (4,99 à 9,14) |
| Recherches web : environ 2 900 (2 575 à 3 284) × 0,03 $ | 87,43 $ (77,25 à 98,53) |
| Total | 94,40 $ (82,25 à 107,67) |
| Total corrigé de l'écart entre la facture de novembre et l'estimation (× 1,11) | **104,79 $ (91,29 à 119,51)** |
| Durée | environ 3 h (2,3 à 3,8 h) |

Le prix des recherches (30 $ pour 1 000 appels) est le tarif public de Mistral ; le facteur 1,11 rapporte la facture de novembre (172,09 $) à l'estimation jetons + recherches des mêmes essais (155,27 $). Lancement accepté par Maxime Goelff le 26/11/2026.

## 6. Écarts au plan

(Aucun à la date du gel.)
