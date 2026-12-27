# Test de décembre 2026 : la règle de lecture des pages

Rapport de synthèse, rédigé le 18/12/2026 par la session Claude à la demande de Maxime Goelff. Les chiffres viennent des fichiers produits par les scripts (section 9) ; rien n'a été recalculé à la main.

Sigles : **FC** = skill `cadre-fact-checking-ia` v2026.11-02 (version publiée) ; **FC+M** = FC + marqueur « (extrait) » ; **FC+L** = FC + règle de lecture des pages + marqueur.

## 1. Résumé

- **La règle de lecture fait réellement lire.** Avec FC+L, 61 % des affirmations chiffrées sourcées s'appuient sur une page effectivement ouverte, contre 24 % avec FC : **+36,9 points [+24,6 ; +47,3]**. Le critère L1 (gain d'au moins 15 points) est atteint.
- **Sans perte d'exactitude constatée.** Sur 144 réponses notées à l'aveugle, la couverture des faits clés est de 94,1 % (FC+L) contre 94,3 % (FC), et les erreurs vérifiées de 0,042 par réponse dans les deux bras. La non-infériorité est **vérifiée** pour les erreurs (L4) et seulement **compatible** pour la couverture (L3) : l'écart est de −0,2 point, mais une perte à peine supérieure à la marge de 3 points n'est pas exclue (borne basse −3,1). Ce verdict est fragile : il dépend d'un ou deux codes (section 4.6).
- **Mais pas de gain de justesse démontré.** Les 12 questions sont presque saturées (94 % de couverture) : le test pouvait montrer une absence de perte, pas un gain.
- **Le coût dépasse le seuil** : FC+L coûte 1,43 fois FC [1,31 ; 1,55], pour un seuil fixé à 1,40 (L2).
- **Le marqueur « (extrait) » n'est pas fiable** : dans FC+L, 33 % des sources non lues ne portent pas le marqueur (44 % avec Large 4). Le critère M1 est « insuffisant » ; le marqueur seul (FC+M) l'est encore plus (77 % avec Large 4).

**Lecture pour la décision.** Selon la grille fixée avant la collecte (`plan_analyse.md`, § 4), l'adoption directe de FC+L supposait L2 ≤ 1,40 et M1 « fiable » : ce n'est pas le cas, et la décision revient à Maxime. Maxime a décidé le 22/12 d'adopter FC+L tel que testé, d'accepter le surcoût et de garder le marqueur avec un avertissement publié sur le site et GitHub (section 7). Garder le marqueur est un écart assumé au plan, qui conseillait de ne pas l'adopter s'il était insuffisant.

## 2. Question et dispositif

**Question.** Exiger que le modèle ouvre au moins une page pour chaque fait majeur, et signale « (extrait) » sinon, rend-il les réponses plus traçables sans dégrader leur exactitude, et à quel coût ?

**Règle testée** (ajoutée à la section « Références » de FC, le reste étant identique octet pour octet) :

> Pour chaque fait majeur (chiffre, date, règle, résultat d'étude), ouvre au moins une page qui l'étaie : un extrait de résultat de recherche ne suffit pas. Si la page n'a pas été ouverte, signale « (extrait) » après la source.

FC+M ne contient que la seconde phrase.

**Collecte** (`01_protocole/protocole.md`, figé le 02/12/2026) : 12 questions (celles de novembre 2026), 3 bras (FC, FC+M, FC+L), 2 modèles par l'API Mistral avec recherche web (Mistral Large 4 et GLM 5.3), 3 répétitions : **216 essais**, collectés les 03 et 04/12/2026. 216 aboutis sur 216 après la relance de 8 erreurs serveur (écart consigné, `ecarts_collecte.md`). Coût : **77,40 $**.

**Plan d'analyse** (`01_protocole/plan_analyse.md`, figé avant la collecte) : unité d'inférence = la question ; IC 95 % par bootstrap sur les 12 questions (4 000 tirages, graine 20261125).

## 3. Niveau 1 : lecture, marqueur et coût (automatique)

### 3.1 Affirmations appuyées sur une page ouverte (test B, critère L1)

| Bras | Large 4 | GLM 5.3 | Les deux |
|:--|--:|--:|--:|
| FC | 12 % | 40 % | 24 % |
| FC+M | 30 % | 52 % | 39 % |
| FC+L | 49 % | 77 % | 61 % |

Part des affirmations chiffrées sourcées dont au moins une URL d'appui a été ouverte. Écarts : FC+L − FC **+36,9 points [+24,6 ; +47,3]** ; FC+M − FC +15,2 [+4,7 ; +25,1]. La part d'affirmations sourcées ne change pas (−0,6 point [−3,6 ; +2,3]) : la règle fait lire, elle ne réduit pas les citations.

### 3.2 Fiabilité du marqueur (critère M1)

« Faux lu » : part des sources non lues du tableau d'audit qui ne portent pas « (extrait) ». Seuil « fiable » : ≤ 10 % et borne haute ≤ 20 % pour chaque modèle.

| Bras | Large 4 | GLM 5.3 | Les deux |
|:--|--:|--:|--:|
| FC (pas de marqueur demandé) | 100 % | 100 % | 100 % |
| FC+M | 76,6 % [64,7 ; 87,9] | 6,2 % [1,6 ; 12,3] | 47,2 % |
| FC+L | 43,6 % [28,7 ; 57,5] | 14,4 % [8,1 ; 21,2] | 33,3 % |

Verdict : **insuffisant** dans les deux variantes. GLM 5.3 applique presque bien le marqueur seul ; Large 4 l'oublie le plus souvent. Les faux « extrait » (page lue marquée à tort) sont rares (1,2 % dans FC+L).

### 3.3 Coût (critères M3 et L2)

| Bras | Recherches / essai | Durée / essai | Coût / essai | Rapport à FC [IC 95 %] | Seuil |
|:--|--:|--:|--:|:--|--:|
| FC | 9,1 | 100 s | 0,302 $ | | |
| FC+M | 10,5 | 96 s | 0,342 $ | 1,13 [1,04 ; 1,21] | 1,10 |
| FC+L | 13,4 | 108 s | 0,430 $ | **1,43 [1,31 ; 1,55]** | 1,40 |

Le surcoût vient des recherches (environ 4 ouvertures de page de plus par essai). Il est le même pour les deux modèles (1,43 et 1,42).

## 4. Niveau 2 : exactitude (FC+L contre FC)

### 4.1 Méthode

Plan figé le 13/12/2026 avant toute notation (`04_niveau2/plan_niveau2.md`, 163 empreintes SHA-256).

- **Réponses** : les 144 réponses de FC et FC+L (72 par bras), anonymisées (identifiants L001 à L144, tableau des sources et marqueur retirés). Le correcteur ne sait ni quels bras sont comparés, ni qu'il y en a deux.
- **Grilles** : celles de novembre 2026, inchangées, plus 6 précisions de lecture ajoutées à la consigne avant la notation (règles 7 à 12 : points contestés, actualité, valeurs attribuées à une étude, critiques, seuils chiffrés, données révisées), à la suite des décisions de Maxime des 12 et 13/12.
- **Correcteurs** : deux sous-agents Claude (Opus et Sonnet), sans recherche web. Code retenu : le code commun, sinon un arbitrage à la source, à l'aveugle.
- **Erreur** : seul un code « inexact » confirmé faux à la source compte comme erreur.
- **Contrôle d'actualité** : les 5 éléments « Actualité » des grilles n'ont pas changé entre le 24/11 et le 03/12/2026.

### 4.2 Accord entre correcteurs

Kappa de Cohen non pondéré, κ = (po − pe) / (1 − pe). Comme une catégorie domine (« exact »), il est donné séparément pour les faits et pour les points contestés.

| Paire | Codes | Accord brut | Kappa (tous codes) | Kappa (faits seuls, 684 codes) |
|:--|--:|--:|--:|--:|
| Claude A – Claude B | 780 | 97,9 % | 0,94 | 0,83 |
| Claude final – Mistral | 780 | 98,8 % | 0,96 | 0,89 |

Sur les points contestés, l'accord est de 99 % mais le kappa vaut 0,00 : presque tous les codes sont « nuance » (effet de prévalence).

### 4.3 Arbitrage

23 cas arbitrés à l'aveugle (désaccords et codes « inexact ») : après la décision ci-dessous, 6 erreurs confirmées (AI Act : 1 ; pression fiscale, millésime Eurostat : 5), 5 « inexact » non confirmés, 11 désaccords tranchés et 1 référence contrôlée dans la réponse d'origine. Un de ces désaccords (L089) a été recodé le 26/12 après contrôle humain (section 4.6).

**Décision de lecture du 18/12/2026** (après la notation, consignée dans `arbitrages/decision_L035_L045.md`) : un chiffre faux affirmé par la réponse à son propre compte compte comme une erreur ; un chiffre faux attribué à une autre source et signalé comme divergent n'en compte pas. Elle a conduit à recoder L045 (rougeole : « un autre média avance […] 123 en 2024 », la réponse retenant 526) en « exact ». L035 reste une erreur. Effet : erreurs FC+L − FC de −0,014 à 0,000 ; verdicts inchangés à cette étape.

### 4.4 Résultats

| Critère | Rang | FC+L | FC | Écart FC+L − FC [IC 95 %] | Marge | Verdict |
|:--|:--|--:|--:|:--|--:|:--|
| Couverture des faits clés (L3) | principal | 94,1 % | 94,3 % | −0,2 pt [−3,1 ; +2,9] | −3 pts | compatible (non-infériorité non établie) |
| Erreurs vérifiées par réponse (L4) | principal | 0,042 | 0,042 | 0,000 [−0,042 ; +0,042] | +0,10 | non-infériorité vérifiée |
| Prémisse traitée | secondaire | 100 % | 100 % | 0 | | pas de perte nette |
| Élément d'actualité présent | secondaire | 76,7 % | 90,0 % | −13,3 pts [−33,3 ; 0,0] | | pas de perte nette |
| Points contestés nuancés | secondaire | 100 % | 100 % | 0 | | pas de perte nette |

Unité : la cellule question × modèle. L'élément d'actualité ne concerne que 5 questions (30 réponses par bras) : l'écart de −13 points n'est pas significatif mais mérite d'être suivi.

**Récence (exploratoire, question sur la progressivité de l'impôt)** : l'étude de 2025 est citée dans 5 réponses sur 6 (FC+L) et 6 sur 6 (FC).

### 4.5 Affirmations hors grille (échantillon, présenté à part)

Les correcteurs ont signalé 456 affirmations douteuses hors grille. Un échantillon de 3 par bras et par question a été vérifié à la source (trois passes, la dernière depuis le PC de Maxime pour joindre les sites bloqués ailleurs). Ces résultats n'entrent pas dans les erreurs (règle du plan).

| Bras | Signalées | Échantillon | Vérifié faux | Vérifié exact | Non vérifié |
|:--|--:|--:|--:|--:|--:|
| FC+L | 227 | 36 | 9 | 25 | 2 |
| FC | 229 | 36 | 15 | 20 | 1 |

Parmi les affirmations tranchées : 26 % fausses (FC+L) contre 43 % (FC). Tendance cohérente avec un effet de la lecture, mais l'échantillon est petit et aucun test n'était prévu : ce n'est pas un résultat.

Les 72 affirmations hors grille restées en attente au test A (novembre) ont été vérifiées dans la même passe (décision de Maxime) : R+ 13 fausses sur 34 tranchées, FC 17 sur 30. Aucun verdict publié du test A ne change.

### 4.6 Contrôle humain du 26/12/2026 et sensibilité

Maxime a contrôlé 7 arbitrages choisis (5 des 6 erreurs vérifiées et 2 cas de la question sur la progressivité). Détail dans `arbitrages/decision_controle_2026-12-26.md`.

- **6 codes inchangés.** Pour L011 et L137, le code a été confirmé par l'auteur après lecture de la justification ; pour L042, après discussion. Un autre, L058, garde son code dans le résultat principal et donne lieu à la variante ci-dessous.
- **1 code corrigé (L089, `absent` → `exact`)** : la règle du 13/12 accepte le livre de 2019 nommément cité, et l'arbitre ne l'avait pas appliquée.

| Codes retenus | Couverture FC+L − FC [IC 95 %] | Verdict |
|:--|:--|:--|
| Avant contrôle | +0,1 [−2,9 ; +3,2] | vérifiée |
| **Référence : L089 corrigé, règles figées avant la notation** | **−0,2 [−3,1 ; +2,9]** | **compatible** |
| Variante : L089 corrigé et règle 9 assouplie (L058 exact) | +0,1 [−2,9 ; +3,2] | vérifiée |

La variante accepte aussi une publication postérieure des mêmes auteurs. Elle ne change qu'un code (L058). Elle est présentée à part, car elle a été envisagée après avoir vu les résultats (décision de Maxime, 26/12). La règle assouplie s'appliquera dès le prochain test.

## 5. Robustesse : troisième correcteur Mistral Large 4

Mistral Large 4 a noté les 144 réponses avec la même consigne, sans recherche web (144 notations valides, 3,89 $). Ses codes n'entrent pas dans le résultat de référence. Règle fixée avant la notation : une conclusion est « robuste » si elle tient avec Claude et avec Mistral.

| Correcteur | Couverture FC+L − FC [IC 95 %] | Non-infériorité |
|:--|:--|:--|
| Claude, après arbitrage et contrôle humain (référence) | −0,2 [−3,1 ; +2,9] | compatible |
| Mistral seul | +1,1 [−2,1 ; +4,3] | vérifiée |
| Claude A seul (avant arbitrage) | −0,3 [−3,1 ; +2,5] | borne basse à −3,1 |
| Claude B seul (avant arbitrage) | −0,2 [−3,1 ; +3,3] | borne basse à −3,1 |

- **Conclusion non robuste pour la couverture** au sens du plan : la non-infériorité est vérifiée avec Mistral, mais pas avec la référence Claude, ni avec les notations brutes de chaque correcteur Claude, qui s'arrêtent aussi à −3,1. Aucun correcteur ne trouve d'écart notable (de −0,3 à +1,1 point) : c'est la précision du test qui manque.
- **Autopréférence** : Mistral ne note pas plus favorablement les réponses de son propre modèle (0,0 point [−1,2 ; +1,2]).
- **Désaccords Claude – Mistral** : 11 arbitrés à l'aveugle avant la décision du 18/12 ; Claude avait raison 9 fois, Mistral 2 fois (L035 et L045, à l'origine de la décision de lecture). Avec le contrôle du 26/12, L089 rejoint aussi le code de Mistral. Il reste 9 désaccords.

## 6. Ce que le test montre et ne montre pas

**Montre** :
- la règle de lecture fait ouvrir et lire nettement plus de pages, avec les deux modèles ;
- elle n'augmente pas les erreurs vérifiées sur ces 12 questions, et aucune baisse de couverture n'est constatée ;
- un LLM ne signale pas fiablement ce qu'il n'a pas lu, même quand on le lui demande : c'est le résultat le plus original du test.

**Ne montre pas** :
- qu'une légère perte de couverture, autour de 3 points, est exclue ;
- un gain de justesse : le test n'était pas conçu pour le détecter, et les questions laissaient peu de marge (94 %) ;
- un effet sur d'autres questions, d'autres langues ou d'autres modèles.

**Formulation proposée pour le site** : « La règle de lecture rend les réponses plus traçables, pour un surcoût de 43 %. Nous n'avons pas constaté plus d'erreurs ni de baisse de couverture des faits clés, mais une légère perte de couverture, autour de 3 points, n'est pas exclue. Un gain de justesse n'est ni démontré ni exclu : il faudra des questions plus difficiles pour le mesurer. »

## 7. Décision sur la skill (Maxime, 22/12/2026)

- **FC+L adopté tel que testé**, règle de lecture et marqueur compris, comme version 2026.12 de `cadre-fact-checking-ia` (texte dans `proposition_skill_2026-12.md`, validé et appliqué le 22/12/2026).
- **Surcoût de 1,43 accepté**, au-dessus du seuil de 1,40 fixé dans le plan.
- **Marqueur conservé, avec un avertissement** placé sur le site et sur GitHub, pas dans la skill : les consignes restent celles de la version testée, à laquelle nos résultats s'appliquent. Le marqueur est fiable quand il apparaît (1,2 % de faux « extrait ») mais pas quand il est absent (33 % de faux « lu »).
- **Contrôle du 26/12** : le passage de L3 à « compatible » ne remet pas la décision en cause, le plan exigeant seulement que L3 et L4 ne soient pas « non vérifiées ».
- **Écart assumé au plan d'analyse**, qui conseillait de ne pas adopter un marqueur « insuffisant ». Raisons : l'abandonner ferait perdre une information fiable quand elle est présente, et la règle de lecture sans marqueur n'a pas été testée.
- Le seul moyen sûr de savoir si une page a été ouverte reste le journal des outils, pas la déclaration du modèle.

## 8. Limites et écarts

- **12 questions** : intervalles larges ; la couverture est proche du plafond.
- **Deux modèles**, tous deux servis par Mistral (Large 4 et GLM 5.3) ; Claude n'a pas été testé comme modèle répondant.
- **Correcteurs Claude**, de la même famille que le modèle qui a aidé à écrire la skill : d'où l'aveugle, l'arbitrage à la source et le contrôle par Mistral.
- **Précisions de lecture** : 6 ajoutées avant la notation, 1 ajoutée après (décision du 18/12, sans effet sur les verdicts à cette date). Le test A n'a pas été recodé.
- **Aveugle partiel** : 5 mentions de lecture (« non ouvert », « extrait de recherche ») restent dans 4 réponses FC+L comme contenu ; et, lors de la préparation de l'arbitrage, l'orchestrateur a vu par erreur le bras d'une réponse (L010, élément sans effet sur les erreurs), l'arbitre ne le connaissant pas.
- **Affirmations hors grille** : 10 restent non vérifiées sur 144 (3 sur 72 pour décembre, 7 sur 72 pour le test A), la plupart trop vagues ou dépendant d'une norme payante ; certaines vérifications reposent sur des extraits ou des relais plutôt que sur le document d'origine.
- **Contrôle humain** : celui prévu au plan a été fait le 13/12/2026, avant la notation, sur 14 cas de finances publiques du test A. Un contrôle complémentaire de 7 arbitrages de décembre a été fait le 26/12/2026, sur des cas choisis et non tirés au hasard (section 4.6).

## 9. Fichiers (dossier `Evaluation_comparative_2026-12_lecture`)

| Contenu | Fichier |
|:--|:--|
| Protocole, plan d'analyse, empreintes | `01_protocole/` |
| Niveau 1, test B, marqueur, coûts | `02_niveau1/niveau1/`, `test_B/`, `marqueur/`, `complements_niveau1.md` |
| Pilote Mistral (test A) | `03_correcteur_mistral/pilote_test_A/` |
| Plan du niveau 2 et empreintes | `04_niveau2/plan_niveau2.md`, `empreintes_niveau2.txt` |
| Notations Claude A, B et Mistral | `04_niveau2/notations/correcteur_A`, `correcteur_B`, `correcteur_M` |
| Arbitrages, affirmations vérifiées, décision du 18/12 | `04_niveau2/arbitrages/` |
| Résultats du niveau 2 | `04_niveau2/resultats_niveau2.md` |
| Comparaison avec Mistral | `04_niveau2/mistral/resultats_mistral_niveau2.md`, `desaccords_arbitres.csv` |
