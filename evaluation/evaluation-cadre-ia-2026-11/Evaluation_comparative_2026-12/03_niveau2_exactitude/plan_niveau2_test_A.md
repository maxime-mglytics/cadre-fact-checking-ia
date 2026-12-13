# Plan du niveau 2 du test A : exactitude de R+ contre FC (validé par Maxime et figé le 26/11/2026, avant la notation)

## 1. Objet

**Décision de Maxime Goelff (26/11/2026)** : adopter R+ (`cadre-fact-checking-reduit-socle`) comme skill d'usage courant **seulement si le niveau 2 montre qu'il ne perd rien en justesse** par rapport à FC (`cadre-fact-checking-ia`, skill complète).

Le niveau 1 du test A a montré que R+ fait mieux que FC sur les liens (hors résultats −1,0 point, pages ouvertes +26 points), pour un coût 1,37 fois plus élevé. Le niveau 2 dit si ses réponses sont aussi justes : faits clés couverts, erreurs vérifiées à la source.

Ce plan complète `../01_protocole/plan_analyse.md` (§ 4, H4), qui reste inchangé. Le critère de couverture qui y figure (marge −3 points) est repris tel quel ; les autres critères (§ 5) sont nouveaux et fixés ici avant toute notation.

## 2. Réponses notées

- **Toutes les réponses abouties des bras R+ et FC** du test A, sans tirage : **142 réponses** (71 + 71), soit 12 questions × 2 modèles × 3 répétitions par bras, moins une réponse non aboutie de R+ et une erreur API de FC.
- P1, P2 et R ne sont pas notés : ils n'entrent pas dans la décision. Les noter doublerait le travail.
- Identifiants anonymes A001 à A142, attribués dans un ordre aléatoire (graine 20261125). La correspondance avec le bras (`echantillon.csv`) n'est lue que par le calcul final.
- Script : `preparer_test_A.py`.

## 3. Grilles et préparation en aveugle

- **Grilles** : les 12 grilles de 2026-11, figées le 25/11/2026 et copiées sans modification (`grilles/`). Le script vérifie que chaque copie a la même empreinte SHA-256 que celle du gel.
- **Date de référence** : les grilles décrivent l'état au 24/11/2026, et les essais du test A datent du 26/11. Un fait des 25-26/11 absent de la grille et cité par une réponse est traité comme une affirmation hors grille (§ 4).
- **Anonymisation** : la fonction de 2026-11 (version 2), importée sans copie et contrôlée par empreinte. Elle est complétée de deux règles propres au test A, ajoutées avant toute notation : retirer l'intitulé « Tableau d'audit » resté seul sur sa ligne (2 réponses), et le mot « Fact-checking » dans un titre (1 réponse).
- **Contrôle automatique** : il ne reste aucune URL, aucune référence [n], aucune mention de MgLytics ou d'une skill, aucun tableau d'audit, aucune étiquette de certitude ni aucune métadonnée du banc (`controle_anonymisation.md`).
- **Aveugle partiel**, comme en 2026-11 : FC suit un plan reconnaissable (sections « Développement » et « Limites et vérifications »), que R+ n'a pas. Les textes de FC sont aussi plus longs (6 008 caractères en moyenne, contre 4 969 pour R+). Les correcteurs ne savent ni quels bras sont comparés, ni qu'il y en a deux.

## 4. Notation et arbitrage

Les règles sont celles de `../../Evaluation_comparative_2026-11/03_niveau2_exactitude/methode_niveau2.md` (§ 4 et 5) :

- **Deux correcteurs indépendants par question** : correcteur A (Claude Opus) et correcteur B (Claude Sonnet). Ce sont 24 sous-agents sans contexte commun et sans recherche web. La consigne de 2026-11 est reprise à l'identique (`notations/consigne_correcteur.md`, empreinte contrôlée).
- **Code retenu** : le code commun aux deux correcteurs. Sinon, l'arbitre tranche.
- **Arbitrage à la source** : chaque désaccord et chaque code « inexact » est vérifié à la source, d'après les sources archivées de 2026-11, puis par recherche web si besoin. Seul le statut **« vérifié faux » compte comme erreur**.
- **Affirmations hors grille** signalées par les correcteurs :
  - un échantillon de 3 par bras et par question (72 au plus, graine 20261125) est vérifié à l'aveugle ;
  - le fichier de travail ne mentionne pas le bras ;
  - le résultat est présenté à part, et n'entre pas dans les erreurs vérifiées par réponse, comme en 2026-11.
- Le script `calcul_niveau2_test_A.py` reprend les règles de `calcul_niveau2.py` (2026-11). Il a été testé hors ligne avec des notations simulées.

## 5. Critères de décision

L'unité est la cellule question × modèle (moyenne des réponses). L'écart R+ − FC est calculé cellule par cellule, avec un IC 95 % par bootstrap sur les 12 questions (4 000 tirages, graine 20261125).

**Critères principaux (non-infériorité)**

| Critère | Marge | « Vérifiée » si | « Compatible » si |
|:--|--:|:--|:--|
| Couverture des faits clés, R+ − FC | −3 points | Borne basse de l'IC ≥ −3 points | Estimation ≥ −3 points, mais borne basse < −3 |
| Erreurs vérifiées par réponse, R+ − FC | +0,10 | Borne haute de l'IC ≤ +0,10 | Estimation ≤ +0,10, mais borne haute > +0,10 |

Un critère est **« non vérifié »** si l'estimation elle-même dépasse la marge.

La marge de +0,10 erreur par réponse revient à tolérer au plus une erreur vérifiée de plus toutes les dix réponses. En 2026-11, les bras faisaient de 0,04 à 0,11 erreur par réponse.

**Critères secondaires**, rapportés sans marge : prémisse traitée, élément le plus récent présent, points contestés nuancés. Chacun est signalé « perte nette » si son IC est entièrement défavorable à R+.

**Lecture pour la décision**

| Résultat | Conclusion |
|:--|:--|
| Les deux critères principaux « vérifiés », aucune perte nette sur un secondaire | R+ ne perd rien en justesse sur ce que mesurent les grilles : la condition de Maxime est remplie |
| Au moins un critère principal « compatible », aucun « non vérifié » | Pas de perte détectée, mais la précision ne permet pas de l'exclure : décision à prendre par Maxime |
| Un critère principal « non vérifié », ou une perte nette sur un secondaire | R+ perd en justesse : non adopté en l'état |

**Précision attendue** : en 2026-11, avec 2 réponses par cellule, les IC de couverture avaient une demi-largeur de 3,5 à 4 points. Avec 3 réponses par cellule, une demi-largeur d'environ 3 points est probable. Pour que le critère de couverture soit « vérifié », R+ devra donc faire au moins aussi bien que FC sur l'estimation. Un résultat « compatible » est plausible.

## 6. Limites connues avant la notation

- **Correcteurs et arbitre d'une seule famille** (Claude), qui a aussi écrit les skills, dont R+.
- **Effet plafond** : en 2026-11, 87 à 94 % des faits clés étaient couverts quel que soit le bras. Les grilles mesurent peu ce qui distingue une réponse excellente d'une bonne réponse.
- **Ce que FC apporte au lecteur et qui n'est pas noté** : la structure (« Développement », « Limites et vérifications »), la lisibilité et les mises en garde. Une non-infériorité sur l'exactitude ne dit rien de ces éléments.
- **Mêmes 12 questions** qu'en 2026-11, choisies par l'auteur. Un résultat sur des questions plus difficiles (test C) peut différer.

## 7. Gel

Avant la première notation, `empreintes_niveau2.py` consigne dans `empreintes_niveau2.txt` les empreintes SHA-256 de ce plan, des scripts, de la consigne, des grilles, de `echantillon.csv` et des 142 réponses anonymisées. Toute modification ultérieure est datée et justifiée au § 8.

## 8. Modifications après le gel

(Aucune.)
