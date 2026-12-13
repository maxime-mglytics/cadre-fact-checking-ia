# Test B : ouverture des sources affirmation par affirmation

## Question

Le niveau 1 compte les **liens** dont la page a été ouverte par le modèle. Il ne dit pas si les **faits** avancés reposent sur une page lue ou seulement sur un extrait de résultat de recherche. Le test B répond à cette question, affirmation par affirmation, sans aucun appel à l'API : il se calcule sur les fichiers `.txt` et `.json` déjà produits par le banc.

Script : `ouverture_par_affirmation.py`. Sorties (dans le dossier passé à `--sortie`) : `test_B_par_essai.csv`, `test_B_par_affirmation.csv`, `resultats_test_B.md`.

## Définitions

| Terme | Définition |
|:--|:--|
| Réponses analysées | Réponses abouties au sens du niveau 1 (`fin = ok`, plus de 1 000 caractères), tentative finale. |
| Affirmation | Phrase, ou ligne d'un tableau de contenu, qui contient au moins un chiffre une fois retirés les références [n], les URL et les marqueurs de liste. C'est une approximation des « faits majeurs » (chiffre, date, article de loi, résultat chiffré). Sont exclus : titres, tableau d'audit, liste numérotée de sources, requêtes recopiées, mention finale. |
| Carte des références | Correspondance [n] → URL, lue dans le tableau d'audit (première colonne → liens de la ligne) ou dans une liste numérotée de sources (« [n] … URL », « n. … URL »). |
| Appui, rattachement « phrase » | URL des références [n] de la phrase (via la carte) et liens placés dans la phrase. |
| Appui, rattachement « bloc » | Même chose pour tout le bloc (lignes contiguës sous un même titre, sans ligne vide). Utile pour les réponses qui regroupent leurs liens en fin de paragraphe (« Sources : … »), fréquentes dans le bras placebo. |
| Statut d'une affirmation | *page ouverte* : au moins une URL d'appui a été ouverte (appel `web_search` avec un argument `url`, même règle qu'au niveau 1) ; *extrait seulement* : des URL d'appui, aucune ouverte ; *référence non résolue* : des [n] absents de la carte ; *sans appui*. |
| Sourcée | Statut *page ouverte* ou *extrait seulement*. |
| Indicateur principal | **Ouvertes / sourcées** : part des affirmations sourcées dont au moins une source a été ouverte. |
| Complétude du tableau d'audit | Références [n] du texte sans ligne au tableau (orphelines) ; lignes non citées ; lignes sans URL ; lignes dont une URL est absente des résultats de recherche (colonne `dans_resultats` du JSON). Un tableau est *complet* s'il n'a ni orpheline, ni ligne sans URL, ni URL hors résultats. |

## Statistiques

Comme au niveau 1 : taux poolés par cellule question × modèle, écarts entre bras avec un IC 95 % par bootstrap sur les questions (4 000 tirages, graine 20261125).

## Contrôles faits sur l'évaluation 2026-11 (25/11/2026)

- Rattachement vérifié de bout en bout sur une réponse (pollution de l'air, Large 4, fact-checking seul 01) : les 11 lignes du tableau sont lues, les 3 pages ouvertes du JSON correspondent aux références [1], [2] et [4], et les statuts des affirmations sont conformes.
- Échantillon d'affirmations relu par statut. Défaut trouvé puis corrigé : des requêtes recopiées étaient comptées comme affirmations (liste numérotée indentée, titre « Requêtes principale réalisées »). Après correction, il reste 1 requête isolée sur 6 499 affirmations.

## Limites

- « Contient un chiffre » est une approximation : une règle énoncée sans chiffre n'est pas comptée, et un numéro d'article est compté.
- « Au moins une page ouverte » ne dit pas que la page ouverte contient le fait : le test mesure la lecture, pas la fidélité de la citation (risque décrit par HalluHard, voir l'analyse du 25/11/2026, § 1.3).
- Le rattachement « bloc » peut attribuer à une affirmation un lien qui porte sur une autre phrase du même paragraphe. Il sert de borne haute ; le rattachement « phrase » sert de borne basse.
- Le bras sans cadre ne cite presque aucun lien : ses parts ne sont pas comparables.
