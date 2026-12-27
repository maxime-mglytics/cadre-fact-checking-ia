# Test de décembre 2026 : lecture des pages, marqueur « (extrait) » et pilote du correcteur Mistral

Préparé hors ligne le 02/12/2026 par la session Claude Code, à la demande de Maxime Goelff. Protocole, plan d'analyse et plan du pilote **validés et figés le 02/12/2026** (`01_protocole/empreintes_sha256.txt`). La clé API n'est lue que par les scripts. Les skills, le banc (v2 et v3) et les dossiers des tests précédents n'ont pas été modifiés.

## État final (26/12/2026)

Test terminé. Lire d'abord `rapport_test_decembre_2026.md` (synthèse, limites, écarts au plan). Résultat principal : règle de lecture adoptée dans la version 2026.12 du cadre ; pages lues +36,9 points, erreurs inchangées, couverture −0,2 point [−3,1 ; +2,9] (« compatible »), coût × 1,43. Le tableau et les listes ci-dessous décrivent la préparation et ne sont plus à jour.

## État pendant la préparation (historique)

| Élément | Statut |
|:--|:--|
| Variantes FC+M et FC+L : `_outils/cadres_variantes/cadre-fact-checking-ia-marqueur.md` et `cadre-fact-checking-ia-lecture.md` | Écrites ; FC v2026.11.24 octet pour octet, plus une ou deux phrases dans « Références » |
| Protocole : `01_protocole/protocole.md` (216 essais) | Validé et figé le 02/12/2026 ; collecte accordée par Maxime le 03/12/2026, lancée le 03/12/2026 à 18 h 15 (date transmise : 3 décembre 2026 ; simulation du jour : 77,35 $ ; estimation ajustée : 75 – 84 – 95 $). **Terminée le 04/12/2026 à 0 h 40** (385 min) : 208 essais aboutis sur 216, tous de plus de 1 000 caractères ; 8 erreurs API conservées sans relance (`protocole.md`, § 4) : 7 × HTTP 503 sur GLM 5.3 / Science_rendement_photovoltaique (2 essais sur 9 dans cette case), 1 × HTTP 520 sur Large 4 / Sante_jeune_intermittent ; 1 réponse vide relancée avec succès. Coût réel estimé : 75,45 $ (jetons 5,91 $ + 2 318 recherches × 0,03 $). **Relance des 8 erreurs** le 04/12 à 1 h 19, sur décision de Maxime (écart consigné dans `01_protocole/ecarts_collecte.md`) : 7 essais aboutis, et l'essai Large 4 / jeune intermittent / FC 03 de nouveau en erreur (HTTP 520) ; 1,60 $. Dernière tentative pour cet essai le 04/12 à 1 h 33, après mise à l'abri du fichier d'erreur : aboutie, 0,35 $. **Total : 216 essais aboutis sur 216, 77,40 $** ; empreintes des textes envoyés identiques dans tous les essais |
| Plan d'analyse : `01_protocole/plan_analyse.md` (critères M1-M3, L1-L4) | Validé et figé le 02/12/2026 |
| Simulation du banc : `01_protocole/simulation_banc.txt` | Faite : 74,77 $ ; estimation ajustée 75 – 84 – 95 $ (`protocole.md`, § 5) |
| Contrôle du marqueur : `02_niveau1/controle_marqueur.py` | Écrit ; essayé à blanc sur le test A et avec un marqueur simulé |
| Correcteur Mistral : `03_correcteur_mistral/correcteur_mistral.py` | Écrit ; simulation (1 à 4 $) et essai de bout en bout avec une API simulée |
| Analyse du pilote : `03_correcteur_mistral/accord_mistral.py` | Écrite ; retrouve l'écart publié R+ − FC (−3,7 points [−6,3 ; −1,1]) |
| Plan du pilote : `03_correcteur_mistral/plan_pilote.md` | Validé et figé le 02/12/2026 |
| Pilote : `03_correcteur_mistral/pilote_test_A/` | Fait le 02/12/2026 : 142 notations valides sur 142, après une nouvelle notation de A018, A050 et A053 (écart consigné, `plan_pilote.md` § 7) ; coût estimé 3,27 $. Kappa Claude – Mistral : 0,93 ; autopréférence : −1,1 [−2,8 ; +0,8]. Arbitrage à l'aveugle des 17 désaccords : Claude 12, Mistral 5. Synthèse dans `synthese_pilote.md`, à valider par Maxime |
| Niveau 1, test B et contrôle du marqueur : `02_niveau1/` | Lancés par Maxime le 04/12/2026 avec les commandes du plan (§ 5) sur les 216 essais. Rapports de coût M3 et L2 et descriptif sans les lignes d'erreur : `complements_niveau1.md`. M1 « insuffisant » dans les deux variantes (Large 4 surtout) ; L1 atteint (+36,9 points) ; M3 1,13 et L2 1,43, au-dessus des seuils. Niveau 2 non commencé |

## Décisions attendues de Maxime avant tout lancement

1. Texte des deux variantes (`protocole.md`, § 3).
2. Bras : FC seul et ajustement de la phrase du site (proposé), ou quatrième bras « cadre complet » (environ 30 $ de plus).
3. Seuils des critères (`plan_analyse.md`, § 2) et du pilote (`plan_pilote.md`, § 6).
4. Parallélisme : 1 essai à la fois (proposé, 6 à 7 h) ou 2 (environ 3,5 h).
5. Accord pour lancer, après une nouvelle simulation et l'annonce du nombre d'essais et du coût : d'abord le pilote (142 notations, 1 à 4 $), puis la collecte (216 essais, environ 84 $).

## Ordre prévu

1. Gel du protocole, du plan d'analyse et du plan du pilote (empreintes SHA-256, copies des versions testées).
2. Pilote du correcteur Mistral sur les 142 réponses du test A, puis analyse d'accord et arbitrage à l'aveugle d'un échantillon de désaccords.
3. Collecte du test de décembre, niveau 1, test B et contrôle du marqueur.
4. Niveau 2 (FC et FC+L) par les deux correcteurs Claude, plus Mistral en complément si le pilote est concluant.
