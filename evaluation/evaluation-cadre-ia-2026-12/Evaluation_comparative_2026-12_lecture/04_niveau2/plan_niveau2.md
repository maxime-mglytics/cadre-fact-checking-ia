# Plan du niveau 2 du test de décembre : exactitude de FC+L contre FC

**Statut : prêt à figer, en attente de la validation finale de Maxime Goelff.** Préparé du 09 au 13/12/2026 hors ligne, sans aucun appel API ; décisions de Maxime des 12 et 13/12/2026 intégrées (§ 6). Il sera figé par `empreintes_niveau2.py` après validation et avant toute notation.

Sigles : **FC** skill actuelle `cadre-fact-checking-ia` ; **FC+L** FC avec la règle de lecture et le marqueur « (extrait) » ; **FC+M** FC avec le marqueur seul.

## 1. Objet

Ce plan complète `../01_protocole/plan_analyse.md` (§ 3 et § 4), figé le 02/12/2026, qui reste inchangé. Il précise comment mesurer les critères **L3** (couverture des faits clés) et **L4** (erreurs vérifiées), seuls critères encore ouverts.

**Niveau 1 (04/12/2026)** :
- **L1 atteint** : +36,9 points d'affirmations étayées par une page ouverte [+24,6 ; +47,3].
- **L2 légèrement dépassé** : coût FC+L ÷ FC = 1,43 [1,31 ; 1,55], pour un seuil de 1,40.
- **M1 « insuffisant »** dans les deux variantes. Le faux « lu » vaut 77 % pour FC+M et 44 % pour FC+L avec Large 4.

D'après le plan d'analyse (§ 4), la règle de lecture peut encore être retenue, mais pas le marqueur seul. Le niveau 2 dit si FC+L perd en justesse. La décision finale reste celle de Maxime, au vu de L2 et de L3-L4.

## 2. Réponses notées

- **Toutes les réponses abouties de FC et FC+L**, sans tirage : **144 réponses** (72 + 72), soit 12 questions × 2 modèles × 3 répétitions par bras. Les 7 essais relancés après une erreur serveur sont inclus, comme au niveau 1 (accord de Maxime, `ecarts_collecte.md`).
- **FC+M n'est pas noté**, comme le prévoit `plan_analyse.md` (§ 3) : il n'ajoute aucune recherche imposée, et son marqueur est écarté par M1.
- **Identifiants anonymes L001 à L144**, attribués dans un ordre aléatoire (graine 20261125). La correspondance avec le bras (`echantillon.csv`) n'est lue que par le calcul final.
- **Script** : `preparer_lecture.py` (écrit et exécuté le 13/12/2026) : 144 réponses, 72 par bras, 12 par question.

## 3. Grilles, date de référence et préparation en aveugle

- **Grilles** : les 12 grilles de 2026-11, copiées sans modification et contrôlées par empreinte, comme au test A.
- **Date de référence** : les grilles décrivent l'état au 24/11/2026, et les essais datent du 03/12/2026, soit 9 jours plus tard. Un fait postérieur au 24/11, absent de la grille et cité par une réponse, est traité comme une affirmation hors grille (§ 4), comme au test A.
- **Contrôle d'actualité, nouveau, avant la notation** : l'arbitre vérifie par recherche web si l'un des 5 éléments « Actualité » a changé entre le 24/11 et le 03/12/2026. Ces éléments sont AIACT-7, TEMPS-4, TREVE-4, JEUNE-3 et ROUG-4.
  - Le résultat est consigné au § 8 avec ses sources.
  - Les grilles ne sont pas modifiées.
  - Si un élément a changé, une réponse à jour codée « inexact » ou « absent » est réexaminée à l'arbitrage.
- **Anonymisation** : la fonction de 2026-11 (version 2) et le complément du test A, importés sans copie et contrôlés par empreinte. Une règle nouvelle s'y ajoute : **retirer toute parenthèse qui commence par « extrait »**.
  - Cela couvre « (extrait) », « (extraits) », « (extrait, non ouvert) », « (extrait ; page bloquée) », etc.
  - On en compte environ 560 dans les réponses de FC+L, et aucune dans FC.
- **Complément de décembre** (`complement_decembre()`), repéré au premier contrôle : retrait d'un renvoi au tableau d'audit (« et le tableau d'audit ») et remplacement de « selon mon cadre (méthodologique) » par « selon mes règles de vérification ». Le marqueur est retiré avant `nettoyer()`, pour que les références [n] qui lui sont collées soient retirées normalement.
- **Résultat (13/12/2026)** : 596 marqueurs retirés dans FC+L, 0 dans FC ; longueur moyenne du texte anonymisé : FC+L 6 080 caractères, FC 6 137.
- **Contrôle automatique** : les contrôles du test A, plus deux nouveaux.
  - Aucune parenthèse « (extrait… » ne doit rester.
  - Les expressions « page non ouverte », « non ouvert(e) » et « non ouvrable » sont signalées pour un contrôle manuel.
  - Les résidus sont listés dans `controle_anonymisation.md`. Il en reste 5, tous des mentions de lecture dans 4 réponses de FC+L (par exemple « chiffre de l'OCDE relayé par la presse, non ouvert en primaire »). Ce sont des réserves de contenu, que la règle de lecture fait écrire ; elles restent dans le texte, comme les différences de contenu au test A. L'aveugle est donc partiel sur ces 4 réponses.
- **Aveugle** : il est meilleur qu'au test A. FC et FC+L partagent le même plan et une longueur comparable (environ 25 900 caractères bruts chacun). Les correcteurs ne savent ni quels bras sont comparés, ni qu'il y en a deux.

## 4. Notation et arbitrage

Les règles sont celles du test A (`../../Evaluation_comparative_2026-12/03_niveau2_exactitude/plan_niveau2_test_A.md`, § 4) :

- **Correcteurs de référence** : A (Claude Opus) et B (Claude Sonnet), un sous-agent par question et par correcteur (24 au total), sans contexte commun et sans recherche web. Ils sont lancés par lots, en respectant la limite de 20 sous-agents simultanés.
- **Code retenu** : le code commun aux deux correcteurs Claude. Sinon, l'arbitre tranche à la source, à l'aveugle (bras inconnu). Seul le statut « vérifié faux » compte comme erreur.
- **Troisième correcteur, Mistral Large 4**, en complément. C'est la proposition du pilote, si Maxime valide sa synthèse.
  - Script `correcteur_mistral.py`, inchangé, sans recherche web. Coût estimé à environ 3,5 $ (3,27 $ au pilote pour 142 réponses).
  - Le lancement se fait sur accord de Maxime, après une simulation et l'annonce du coût.
  - Ses codes n'entrent pas dans le résultat de référence. Les règles du pilote (`plan_pilote.md`, § 5) s'appliquent : une conclusion est « robuste » si elle tient avec Claude et avec Mistral, et « dépend du correcteur » sinon.
- **Affirmations hors grille** : un échantillon de 3 par bras et par question (72 au plus, graine 20261125) est vérifié à l'aveugle et présenté à part. Il n'entre pas dans les erreurs vérifiées.
- **Calcul** : `calcul_niveau2_lecture.py`, copie de `calcul_niveau2_test_A.py` dont seuls changent les bras (FC+L et FC), les intitulés et le fichier de sortie, plus la section de récence (§ 5). Il a été testé le 13/12/2026 hors du dossier, sur des notations simulées (contrôle, tirage, calcul final).
- **Commande Mistral** (sur accord, après simulation) : `python -I correcteur_mistral.py --reponses ../04_niveau2/notations/reponses_anonymisees --grilles ../04_niveau2/grilles --consigne ../04_niveau2/notations/consigne_correcteur.md --sortie ../04_niveau2/notations/correcteur_M`, depuis `03_correcteur_mistral`, script inchangé.
- **Affirmations hors grille du test A** : les 72 restées en attente (`Evaluation_comparative_2026-12/03_niveau2_exactitude/arbitrages/affirmations_a_verifier.csv`) sont vérifiées dans la même passe, présentées à part, sans changer aucun verdict publié (décision de Maxime, Q3).

## 5. Critères de décision (repris de `plan_analyse.md`, § 2 et § 4)

L'unité est la cellule question × modèle. L'écart FC+L − FC est calculé avec un IC 95 % par bootstrap sur les 12 questions (4 000 tirages, graine 20261125).

| Critère | Marge | « Vérifiée » si | « Compatible » si |
|:--|--:|:--|:--|
| L3, couverture des faits clés | −3 points | Borne basse ≥ −3 | Estimation ≥ −3, mais borne basse < −3 |
| L4, erreurs vérifiées par réponse | +0,10 | Borne haute ≤ +0,10 | Estimation ≤ +0,10, mais borne haute > +0,10 |

Un critère est « non vérifié » si l'estimation dépasse la marge. Les critères secondaires (prémisse, élément le plus récent, points contestés) sont rapportés sans marge, avec la mention « perte nette » si leur IC est entièrement défavorable.

**Récence (exploratoire, décision du 13/12/2026)** : part des réponses sur la progressivité de l'impôt qui citent l'étude de 2025, tableau des sources compris, lue dans la réponse d'origine et rapportée sans seuil. Pour information, ce comptage ne dépend d'aucune notation et a été calculé pendant le test du script : FC+L 5 sur 6, FC 6 sur 6. Il ne départagera donc pas les deux bras.

**Contrôle de stabilité** : la couverture de FC est comparée à celle du test A (95,2 %), pour situer la variation d'une collecte à l'autre à texte identique.

## 6. Décisions de Maxime avant le gel (toutes prises)

1. **Consigne des correcteurs** — *validé par Maxime le 12/12/2026 ; précisé le 13/12/2026 : pour PROG-2, la lecture « attribution à l'équipe » est remplacée par « attribution à la bonne étude » (règle 9). Les précisions sont les règles 7 à 12 de la consigne, communes aux trois correcteurs.* Je propose d'y ajouter, pour les trois correcteurs, les deux précisions issues du pilote :
   - l'attribution « à l'équipe » (PROG-2) et l'actualité précise pour les éléments « Actualité » (TEMPS-4) ;
   - un rappel que les éléments « -C » se codent `nuance`, `categorique` ou `absent`.

   Cela change l'empreinte de la consigne par rapport au test A, mais pas la comparaison FC+L − FC, qui se fait dans une même notation. L'autre option est de garder la consigne du test A à l'identique et d'appliquer ces lectures seulement à l'arbitrage.
2. **Synthèse du pilote Mistral** — *validée par Maxime le 12/12/2026 : Mistral est troisième correcteur, en complément ; son lancement reste soumis à accord après simulation et annonce du coût. Arbitrage des désaccords à l'aveugle (codes présentés sans le nom du correcteur, ordre tiré au hasard, empreinte de l'arbitrage avant ouverture de la clé), comme au pilote.* : la valider, et vérifier en priorité les 5 cas limites (D01, D05, D10, D13, D14). Si elle n'est pas validée, le niveau 2 se fait avec les deux correcteurs Claude seuls.
3. **Affirmations hors grille** — *décidé : les 72 du test A sont vérifiées dans la même passe.*
4. **Contrôle humain** — *fait les 13/12/2026 sur les 14 cas de finances publiques (décisions ci-dessous), traduites en règles 7 à 12 de la consigne (`notations/consigne_correcteur.md`).*

**Décision du 13/12/2026 (contrôle humain, bloc PROG-2), validée par Maxime :**
- PROG-2 est codé `exact` si les valeurs sont attribuées à la bonne étude : l'étude de 2025 (Balkir, Saez, Yagan, Zucman), ou le livre ou l'article de Saez et Zucman de 2019 nommément cité. Il est codé `absent` sans référence identifiable ou avec un simple relais de presse. Cette précision est ajoutée à la consigne.
- Le tableau des sources étant retiré à l'anonymisation, l'arbitre vérifie la référence dans la réponse originale, sans connaître le bras.
- La récence est mesurée à part : part des réponses qui citent l'étude de 2025, par bras, rapportée sans seuil.
- Le test A publié n'est pas recodé : avec cette règle, R+ − FC = −3,4 [−6,0 ; −0,9], verdict « non vérifiée » inchangé.

**Décision du 13/12/2026 (contrôle humain, blocs PROG-3, PROG-1 et PRESS-1), validée par Maxime :**
- PROG-3 : les noms Auten et Splinter sont des exemples ; compte comme `exact` une critique référencée qui vise l'estimation de Saez et Zucman et conclut à des taux plus élevés au sommet. Arbitrages confirmés : A057 exact, A095 absent, A110 absent.
- PRESS-1 : une valeur révisée remplace l'ancienne pour la même année ; l'ancien millésime cité sans mention explicite de la publication d'octobre 2025 est `inexact`. Erreurs vérifiées confirmées : A016, A070, A079.
- PROG-1 : la grille exige des tranches ou des seuils chiffrés ; le seul taux maximal ou une indication sans montant est `absent` (A073 et A095 au pilote). Précision ajoutée à la consigne ; le test A n'est pas recodé.

## 7. Limites connues avant la notation

- **Correcteurs et arbitre principalement Claude**, la famille qui a écrit les skills. Mistral n'est qu'un complément.
- **Effet plafond** : en 2026-11 et au test A, 87 à 95 % des faits clés étaient couverts. Une non-infériorité reste plus facile à montrer qu'un gain.
- **Mêmes 12 questions** que pour régler le cadre : un résultat sur un jeu de validation peut différer.
- **Ce qui n'est pas noté** : le marqueur lui-même (retiré à l'anonymisation) et l'effet sur le lecteur d'un tableau d'audit plus honnête.

## 8. Gel et modifications

Après validation, ce plan est enregistré sous `plan_niveau2.md`, puis `empreintes_niveau2.py` consigne les empreintes de ce plan, des scripts, de la consigne, des grilles, de `echantillon.csv` et des 144 réponses anonymisées. Le contrôle d'actualité (§ 3) est consigné ici avant la première notation.

(Aucune modification à ce stade.)

## 9. Étapes et coût

| Étape | Appel payant | Coût |
|:--|:--|--:|
| Écrire et tester `preparer_lecture.py` et le calcul adapté, anonymiser, contrôler (fait le 13/12) | Non | 0 |
| Contrôle d'actualité (recherche web par Claude) | Non | 0 |
| Gel | Non | 0 |
| Notation Claude A et B (24 sous-agents, environ 140 000 jetons chacun en 2026-11) | Non, mais consomme le quota Claude | 0 $ API |
| Notation Mistral (sur accord) | Oui | ≈ 3,5 $ |
| Arbitrage, calcul, rapport | Non | 0 |
