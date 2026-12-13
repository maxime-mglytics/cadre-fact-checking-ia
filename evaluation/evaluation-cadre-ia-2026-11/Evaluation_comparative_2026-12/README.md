# Évaluation comparative, série 2 (tests A et B) : collecte du test A terminée, niveau 1 calculé

Suite de `../Evaluation_comparative_2026-11/`, d'après l'analyse `../Analyse_cadre_methodologique_IA_par_Claude-Opus-5.5_2026-11-25.md` (sections 3 à 5). Périmètre retenu par Maxime Goelff le 25/11/2026 : **test A** (ablation : placebo long, cadres réduits) et **test B** (ouverture des sources affirmation par affirmation). Les tests C (questions difficiles), D (bras Claude) et E (calibration) sont reportés après les résultats du test A.

## État au 26/11/2026

| Élément | Statut |
|:--|:--|
| Bras P2, placebo long : `_outils/cadres_placebo/placebo-long.md` (11 185 caractères envoyés) | Validé par Maxime |
| Bras R+ : `_outils/cadres_variantes/cadre-fact-checking-reduit-socle.md` (3 879 caractères) | Écrit ; texte exact de FC rétabli (voir plus bas) |
| Bras R : `MgLytics/skills/cadre-fact-checking-reduit.zip` (1 172 caractères) | Existant, non modifié |
| Banc v3 : `_outils/lancer_tests_mistral_v3.py` | Écrit, testé hors ligne ; simulation du test A faite |
| Calcul du niveau 1 paramétrable : `02_niveau1_indicateurs_automatiques/calcul_niveau1_v3.py` | Écrit ; reproduit l'évaluation 2026-11 |
| Test B : `02_niveau1_indicateurs_automatiques/ouverture_par_affirmation.py` | Écrit ; calculé sur les 384 essais de 2026-11 (`test_B_2026-11/`) |
| Protocole et plan d'analyse figés : `01_protocole/protocole.md`, `plan_analyse.md`, `empreintes_sha256.txt`, `versions_testees/` | Figés le 26/11/2026 avant la collecte |
| Collecte du test A : **360 essais (3 répétitions)**, environ 105 $ estimés | Lancée le 26/11/2026 avec l'accord de Maxime ; console : `collecte_test_A_console.log` |
| Collecte terminée (26/11/2026, 267 min) : 360 essais finaux, 353 abouties, 2 erreurs API (HTTP 429), 5 incomplets | Écarts : `01_protocole/ecarts_collecte.md` ; empreintes des données : `01_protocole/empreintes_sha256.txt` |
| Analyse figée : `02_niveau1_indicateurs_automatiques/test_A/`, `test_A_cout_jetons/`, `test_B_test_A/` | Calculée le 26/11/2026 ; commandes du plan § 5, sans modification |
| Errata de l'évaluation 2026-11 (liens reconstruits ÷ 2 à 3, coût × 1,6 à 2) : `errata_evaluation_2026-11.md` | Appliqué le 26/11/2026 au rapport, à la synthèse PDF et aux journaux (versions d'origine dans `../Evaluation_comparative_2026-11/04_rapport/_avant_errata_2026-11-26/`) ; site et LinkedIn : Maxime |
| Niveau 2 du test A (R+ contre FC, 142 réponses) : `03_niveau2_exactitude/` | Plan validé et figé le 26/11/2026 (17 h 00) ; double notation et arbitrage faits ; couverture R+ − FC −3,7 points [−6,3 ; −1,1] : critère « non vérifié », R+ non adopté en l'état. Affirmations hors grille (72 tirées) : vérification à faire |

## Bras du test A

12 questions (`_outils/prompts.txt`, inchangé) × 5 bras × 2 modèles × 3 répétitions = 360 essais (4 répétitions prévues au départ ; 3 retenues pour rester dans le budget du mois, voir `01_protocole/protocole.md` § 2), collectés en une seule commande, les bras entrelacés dans un ordre tiré au hasard.

| Label au banc | Bras | Contenu |
|:--|:--|:--|
| `placebo` | P1 | Consigne courte, 110 caractères (identique à 2026-11) |
| `placebo-long` | P2 | P1 en tête, une phrase de cadrage, puis un texte descriptif sur la céramique, sans aucune consigne ; même longueur que FC |
| `fact-checking-reduit` | R | Cinq règles (liens, lecture, réfutation, millésime, certitude) |
| `fact-checking-reduit-socle` | R+ | R + cadrage de la demande, causalité et temporalité, orientation éditoriale, tableau d'audit et mention finale |
| `fact-checking-ia` | FC | Skill complète v2026.11.24, identique à 2026-11 (empreinte SHA-256 `289adb02e7c3…` du texte envoyé) |

R+ est un sous-ensemble de FC : chaque phrase reprend FC mot pour mot (ou les règles de R), à la casse près. Deux écarts au texte proposé dans l'analyse (§ 5.3), sur décision de Maxime (« rétablir le texte exact ») : les quatre passages condensés sont remplacés par le texte de FC, et la ligne d'exemple du tableau d'audit de FC est rétablie. Le renvoi « (voir « Références ») » est retiré, car cette section n'existe pas dans R+.

## Hypothèses

Figées dans `01_protocole/plan_analyse.md` (critères, marges, calculs) : H1 (R obtient au moins 80 % du gain de FC, pour au plus la moitié du coût complet jetons + recherches), H2 (P2 ne fait pas mieux que P1), H4 (R+ non inférieur à FC, pour un coût et une durée inférieurs).

## Constat sur le banc v2 : liens hors résultats sous-estimés

En testant le v3, on a trouvé que le banc v2 compte comme « vue par le modèle » toute URL qui figure dans les sorties de l'API, y compris dans les messages du modèle lui-même (texte et réflexion). Recalcul sur l'évaluation 2026-11 avec la définition de `methode_niveau1.md` (script `controle_liens_hors_resultats.py`) :

| Bras | Banc v2 | Définition stricte (borne haute) |
|:--|--:|--:|
| Placebo | 3,3 % | 4,4 % |
| Fact-checking seul | 0,7 % | 1,5 % |
| Cadre complet | 1,0 % | 2,3 % |

La réduction par rapport au placebo devient environ **3 fois** (fact-checking seul) et **2 fois** (cadre complet), au lieu de « 3 à 5 fois ». Le v3 applique la définition stricte (`liens_hors_resultats`) et garde la valeur selon la définition v2 (`liens_hors_resultats_def_v2`). Le rapport 2026-11 n'a pas été modifié.

## Vérifications faites (hors ligne, sans appel à l'API)

- `calcul_niveau1_v3.py` sur `Tests_serie_12_questions` : `donnees_par_essai.csv` identique octet par octet à celui de 2026-11 ; `resultats_niveau1.md` identique à l'exception des deux lignes de provenance.
- Banc v3 rejoué sur les 363 réponses abouties de 2026-11 : résultats de recherche, recherches, liens cités et pages ouvertes identiques au journal v2 et au niveau 1 ; colonne « définition v2 » identique au journal v2.
- Essai de bout en bout du v3 avec une API simulée (une réponse réelle rejouée, puis une erreur 503) : journal au format v3, date figée, erreur conservée dans le journal et dans un JSON à part, clé absente des fichiers, ordre des bras aléatoire et reproductible.
- `lancer_tests_mistral.py` (v2) inchangé : SHA-256 `48ecf4aa…cdfe7`, identique à la copie de `../Evaluation_comparative_2026-11/01_protocole/versions_testees/`.

## Commandes

Depuis `_outils`, simulation (aucun appel, aucune clé lue, aucun dossier créé) :

```
python lancer_tests_mistral_v3.py --simulation --racine ../Tests_serie_A_ablation --repetitions 4 --cadres cadres_placebo/placebo.md cadres_placebo/placebo-long.md ../../../skills/cadre-fact-checking-reduit.zip cadres_variantes/cadre-fact-checking-reduit-socle.md ../../../skills/cadre-fact-checking-ia.zip --bras placebo,placebo-long,fact-checking-reduit,fact-checking-reduit-socle,fact-checking-ia
```

La collecte réelle est la même commande, sans `--simulation`. Elle ne doit être lancée qu'après l'accord de Maxime.

Analyse, depuis `02_niveau1_indicateurs_automatiques` :

```
python calcul_niveau1_v3.py --donnees ../../Tests_serie_A_ablation --sortie test_A --bras-test-a --gains "R:P1:FC" "R+:P1:FC"
python ouverture_par_affirmation.py --donnees ../../Tests_serie_A_ablation --sortie test_B_test_A --bras-test-a
```
