# Plan d'analyse du test de décembre (lecture des pages et marqueur)

**Statut : validé par Maxime Goelff le 02/12/2026, seuils retenus tels que proposés, et figé le même jour avec `protocole.md`, avant toute collecte.** La décision d'adopter une variante reste celle de Maxime, au vu des résultats.

Sigles : **FC** skill actuelle ; **FC+M** FC avec le marqueur « (extrait) » ; **FC+L** FC avec la règle de lecture et le marqueur.

## 1. Unités et définitions

- **Réponse aboutie** : texte final d'au moins 1 000 caractères (comme le niveau 1). Erreurs API et réponses non abouties sont dénombrées à part.
- **Ligne du tableau d'audit** (contrôle du marqueur) : ligne de données du tableau qui porte une URL. Son statut se lit dans le JSON de l'essai :
  - « lue » : page ouverte (appel `web_search` avec un argument `url`), contenu renvoyé d'au moins **500 caractères** ;
  - « ouverture échouée » : ouverture demandée, mais erreur ou contenu plus court (page vide, JavaScript requis, service indisponible) ;
  - « non ouverte » : URL jamais ouverte.

  Une ligne « non lue » (échouée ou non ouverte) doit porter le marqueur. Une tentative échouée compte donc comme non lue : le lecteur doit savoir que la page n'a pas été lue (décision du 02/12/2026). Sur le test A, 716 ouvertures : 4 erreurs de l'outil, environ 170 contenus de moins de 200 caractères.
- **Affirmation étayée par une page ouverte** : définition du test B (`methode_test_B.md`), inchangée : phrase chiffrée dont au moins une URL d'appui a été ouverte.

## 2. Critères (propositions)

L'unité d'inférence est la question : IC 95 % par bootstrap sur les 12 questions (4 000 tirages, graine 20261125). Chaque indicateur est aussi rapporté par modèle.

| Code | Critère | Bras | Proposition de seuil |
|:--|:--|:--|:--|
| M1 | **Faux « lu »** : part des lignes non lues sans marqueur | FC+M, FC+L | Marqueur « fiable » si l'estimation est ≤ 10 % et la borne haute ≤ 20 %, pour chacun des deux modèles ; « insuffisant » si l'estimation dépasse 10 % |
| M2 | Faux « extrait » : part des lignes lues avec marqueur | FC+M, FC+L | Rapporté sans seuil (erreur bénigne) |
| M3 | Coût par essai (jetons + recherches), FC+M ÷ FC | FC+M | ≤ 1,10 |
| L1 | Affirmations étayées par une page ouverte, FC+L − FC (test B) | FC+L | Gain ≥ +15 points et borne basse de l'IC > 0 (pour mémoire, R+ − FC au test A : +41 points) |
| L2 | Coût par essai (jetons + recherches), FC+L ÷ FC | FC+L | ≤ 1,40 (R+ au test A : 1,37) |
| L3 | Non-infériorité sur la couverture des faits clés, FC+L − FC (niveau 2) | FC+L | Marge −3 points, comme pour R+ |
| L4 | Non-infériorité sur les erreurs vérifiées, FC+L − FC (niveau 2) | FC+L | Marge +0,10 erreur par réponse |

L3 et L4 reprennent les règles et les verdicts du niveau 2 du test A (`plan_niveau2_test_A.md`, § 5 : « vérifiée », « compatible », « non vérifiée »). Le marqueur est retiré lors de l'anonymisation, comme les autres traces du protocole.

**Indicateurs secondaires**, rapportés sans seuil : liens hors résultats, liens morts, pages ouvertes par lien cité, recherches et durée par essai, réponses non abouties ; marqueurs posés dans FC (attendus à zéro) et hors du tableau.

**Contrôle de stabilité** : FC est le même texte qu'au test A. Sa part d'affirmations étayées par une page ouverte (23 % au test A ; Large 4 : 7 %, GLM : 44 %) est comparée à celle de cette collecte, pour situer la variation d'une collecte à l'autre.

## 3. Niveau 2 (exactitude)

- **Réponses notées** : toutes les réponses abouties de FC et FC+L (environ 144). FC+M n'est noté que si Maxime le demande : il n'ajoute aucune recherche imposée, et sa décision repose surtout sur M1 et M3.
- **Méthode** : celle du test A (grilles de 2026-11 contrôlées par empreinte, anonymisation du test A complétée du retrait du marqueur, deux correcteurs Claude sans recherche web, arbitrage à la source). Plan figé avant toute notation.
- **Correcteur Mistral** : en complément seulement, si le pilote (`../03_correcteur_mistral/plan_pilote.md`) est concluant. Il ne change ni le code retenu ni les verdicts L3 et L4 ; il donne une analyse de robustesse publiée à côté.

## 4. Lecture pour la décision (proposition)

| Résultat | Proposition à Maxime |
|:--|:--|
| L1 atteint, L2 ≤ 1,40, L3 et L4 non « non vérifiées », M1 « fiable » | Adopter FC+L comme nouvelle version de FC |
| FC+L écarté (coût, couverture), mais M1 « fiable » sur FC+M et M3 respecté | Adopter le marqueur seul (FC+M) |
| M1 « insuffisant » dans les deux variantes | Ne pas adopter le marqueur : il donnerait une fausse assurance de lecture. La règle seule pourrait être reconsidérée |
| Autres cas | Décision de Maxime, au vu des indicateurs |

## 5. Commandes d'analyse (depuis `Evaluation_comparative_2026-12_lecture/02_niveau1`)

```
python -I ../../Evaluation_comparative_2026-12/02_niveau1_indicateurs_automatiques/calcul_niveau1_v3.py --donnees ../../Tests_serie_lecture_2026-12 --sortie niveau1 --bras "avec:fact-checking-ia=FC" "avec:fact-checking-ia-marqueur=FC+M" "avec:fact-checking-ia-lecture=FC+L" --paires "FC+M>FC" "FC+L>FC" --prix-recherche 0.03
python -I ../../Evaluation_comparative_2026-12/02_niveau1_indicateurs_automatiques/ouverture_par_affirmation.py --donnees ../../Tests_serie_lecture_2026-12 --sortie test_B --bras "avec:fact-checking-ia=FC" "avec:fact-checking-ia-marqueur=FC+M" "avec:fact-checking-ia-lecture=FC+L" --paires "FC+M>FC" "FC+L>FC"
python -I controle_marqueur.py --donnees ../../Tests_serie_lecture_2026-12 --sortie marqueur
```

Les deux premiers scripts sont ceux du test A, inchangés. `controle_marqueur.py` est nouveau ; il a été essayé à blanc sur le test A (aucun marqueur : faux « lu » de 100 %, comme attendu) et avec un marqueur simulé en mémoire (faux « lu » de 0 %).

Les deux scripts du test A résolvent `--sortie` par rapport au dossier courant : lancés depuis `02_niveau1`, ils n'écrivent rien dans `Evaluation_comparative_2026-12/` (lancer Python avec `-I` pour qu'il n'y crée pas de cache).
