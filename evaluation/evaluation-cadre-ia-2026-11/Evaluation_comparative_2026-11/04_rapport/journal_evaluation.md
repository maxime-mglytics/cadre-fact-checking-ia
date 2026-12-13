# Journal de l'évaluation

Chronologie des décisions, des écarts au plan et des erreurs de l'évaluateur. Ce journal est tenu pour que les choix méthodologiques soient traçables.

## Chronologie

| Date | Étape |
|:--|:--|
| 24/11/2026 matin | Série de 24 essais (3 questions, 4 bras, 1 répétition), skills du matin. |
| 24/11 après-midi | Série de 72 essais (3 questions, 4 bras, 3 répétitions), skills de l'après-midi ; banc v2 (mesure des liens, relance des tours incomplets). |
| 24/11 soir | Modification des skills : définition de la source primaire par sa fonction, plafond étendu à toute étude seule, règle du dernier millésime, puis « ne pas comparer des millésimes différents » (B). Essai de contrôle de 24 essais. |
| 24/11, 18:53 – 21:59 | Collecte principale : 12 questions × 3 bras (sans cadre, fact-checking seul, cadre complet) × 2 modèles × 4 répétitions. |
| 25/11, 00:58 – 01:29 | Collecte du bras placebo (96 essais). |
| 25/11 | Niveau 1 calculé ; échantillon du niveau 2 tiré ; dossier d'évaluation constitué. |
| 25/11 | 12 grilles établies (43 sources, 40 archivées publiquement) et figées par empreinte ; anonymisation ; plan d'analyse figé. |
| 25/11 | Double notation (24 correcteurs, interrompus par la limite d'usage puis repris) ; correction de l'anonymisation et renotation de 39 réponses. |
| 25/11 | Arbitrage des 37 cas de grille ; vérification d'un échantillon de 84 affirmations hors grille ; rapport final. |

Les séries antérieures (`../Tests_2026.11.24/`, `../Tests_controle_2026.11.24_soir/`) ont servi à mettre au point les skills. Elles ne font pas partie de cette évaluation, sauf comme point de comparaison qualitatif sur les questions 1 à 3.

## Décisions méthodologiques

| Date | Décision | Raison |
|:--|:--|:--|
| 24/11 | Le banc mesure et n'altère jamais les réponses. | Ne pas « modifier le thermomètre pour qu'il corresponde à la température souhaitée » (M. Goelff). |
| 24/11 | Garder les 3 questions d'économie dans la série de 12. | Disposer d'un point de comparaison avec les séries antérieures. |
| 24/11 | 4 répétitions par cellule. | Coût faible, comparaisons plus stables. |
| 25/11 | Ajouter un bras placebo (consigne courte). | Distinguer l'effet du protocole de celui d'une simple demande de sources. |
| 25/11 | Pas de notation humaine. Deux correcteurs automatiques indépendants et un arbitrage à la source les remplacent. | Notation humaine trop chronophage, domaines hors expertise du commanditaire. |
| 25/11 | L'usage des niveaux de certitude du protocole (calibration) n'est pas évalué. | Choix du commanditaire. Seuls les critères communs à tous les bras sont retenus. |
| 25/11 | Niveau 2 sur 2 réponses sur 4 par cellule (188 réponses). | Première mesure ; extension possible si les écarts sont serrés. |
| 25/11 | Affirmations hors grille : vérification d'un échantillon de 84 (tirage aveugle, 7 par question) plutôt que des 476. | Coût d'une vérification exhaustive ; décision du commanditaire. |
| 25/11 | Pas de modification de la skill pour interdire « Je peux confirmer » sur des chiffres modélisés publiés par un organisme. | Les modèles qui font consensus (climat, par exemple) doivent rester confirmables. La voie « 2 à 3 sources indépendantes concordent » le permet déjà. |

## Erreurs de l'évaluateur (Claude)

| Date | Erreur | Correction |
|:--|:--|:--|
| 24/11 | La « révision 2024 » d'Eurostat citée par un modèle (série v2026.11) avait été jugée fausse de mémoire. | Vérifiée à la source (Statistics Explained, publication du 29/10/2026) : elle est réelle. Belgique 45,2 %, France 45,1 %, Danemark 44,6 % en 2024 révisé. Cette erreur fonde la règle « la mémoire de l'évaluateur n'est jamais une référence ». |
| 24/11 | Plusieurs liens reconstruits du bras fact-checking seul avaient été attribués à l'absence de la règle du lien exact dans cette skill. | La règle y figurait déjà. Erreur signalée par un second Claude chargé de relire le travail. L'explication a été retirée. |
| 25/11 | **Anonymisation biaisée (version 1).** Le script retirait toutes les lignes de tableau Markdown pour supprimer le tableau d'audit, mais il supprimait aussi des tableaux de contenu. Cela a touché 39 réponses sur 188 : 21 sans cadre, 16 placebo, 2 cadre complet, 0 fact-checking seul. Les bras sans protocole ont donc été notés sur un texte amputé, au risque de sous-estimer leur couverture. Signalé indirectement par un correcteur (« tableaux vides »). | Script corrigé (version 2 : seuls les tableaux d'audit sont retirés), réponses régénérées dans `notations/reponses_anonymisees_v2/`, liste dans `notations/reponses_modifiees_v2.txt`. Les 39 réponses sont renotées par les deux correcteurs sur la version 2 ; leurs notes de la version 1 sont conservées à part et remplacées dans le calcul. |
| 25/11 | Une analyse qualitative des 282 réponses de la collecte principale a été présentée comme « l'analyse des données », alors qu'elle reposait sur des extraits ciblés et non sur une lecture complète. | Méthode explicitée au commanditaire. C'est l'une des raisons de ce dossier et de la notation systématique du niveau 2. |
| 26/11 | **Deux chiffres du niveau 1 surestimés** (constat fait en testant le banc v3). (1) Le banc v2 tenait pour « vue » une URL écrite par le modèle lui-même : liens hors résultats 3,3 / 0,7 / 1,0 % au lieu de 4,4 / 1,5 / 2,3 % (placebo, fact-checking seul, cadre complet) selon la définition de `methode_niveau1.md` ; réduction de 2 à 3 fois, et non de 3 à 5. (2) Le coût ne comptait que les jetons, sans les recherches web facturées (plus de 90 % de la facture) : surcoût de 1,6 à 2 fois, et non de 3 à 4. | Errata appliqué le 26/11 sur décision de Maxime : `rapport.md` (encadré), synthèse PDF régénérée, journal de travail. Recalculs : `../../Evaluation_comparative_2026-12/errata_evaluation_2026-11.md`. Versions d'origine : `_avant_errata_2026-11-26/`. |

## Incidents du niveau 2

- **Interruption** : la limite d'usage du compte a été atteinte pendant la notation (20 correcteurs simultanés, environ 140 000 jetons chacun). 19 correcteurs ont été interrompus, puis repris après la levée de la limite, par lots de 6, à partir de leur état sauvegardé.
- **Plafond de la plateforme** : 20 sous-agents au plus en même temps ; les derniers correcteurs ont été lancés au fur et à mesure.

## Écarts au plan

Voir `../01_protocole/protocole.md`, § 6 : erreurs API, réponses non abouties de Large 4 sans cadre, décalage de date du placebo, absence de placebo de même longueur.
