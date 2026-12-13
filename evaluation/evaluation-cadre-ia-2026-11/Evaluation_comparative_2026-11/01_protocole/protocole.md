# Protocole expérimental

## 1. Plan

| Facteur | Modalités |
|:--|:--|
| Questions | 12 (liste ci-dessous) : 3 d'économie et d'IA, 3 de droit, 3 de santé, 3 de science appliquée |
| Bras | 4 : sans cadre, placebo, fact-checking seul, cadre complet |
| Modèles | 2 : `zai-glm-5-3` (Z.ai GLM 5.3 hébergé par Mistral) et `mistral-large-4` |
| Répétitions | 4 par question, bras et modèle |
| Total | 12 × 4 × 2 × 4 = **384 essais** |

## 2. Bras

Le texte du bras est placé dans le champ `instructions` (prompt système) de l'API, précédé de la ligne « Date du jour : … ». La question est envoyée telle quelle comme message de l'utilisateur.

| Bras | Contenu du prompt système | Taille (hors date) | Fichier |
|:--|:--|--:|:--|
| Sans cadre | Rien | 0 | — |
| Placebo | « Vérifie les faits à l'aide de sources récentes. Cite tes sources avec leur lien. Signale ce qui est incertain. » | 110 caractères | `versions_testees/placebo.md` |
| Fact-checking seul | Corps de la skill `cadre-fact-checking-ia` | 11 196 caractères | `versions_testees/cadre-fact-checking-ia.md` |
| Cadre complet | Corps des deux skills | 24 510 caractères | `versions_testees/cadre-fact-checking-ia.md` et `sources-academiques.md` |

L'en-tête YAML des skills n'est pas envoyé au modèle. Les skills portent l'étiquette de version « 2026.11.24 », mais leur texte a été modifié le 24/11 au soir (définition de la source primaire, règle du millésime) : la version testée est identifiée par son empreinte dans `empreintes_sha256.txt`, non par son étiquette.

Le placebo répond à la question : « une consigne courte suffit-elle à obtenir le même résultat que le protocole ? ». Il ne contrôle pas l'effet de la longueur du prompt (un placebo de même longueur n'a pas été testé).

## 3. Questions

Fichier source : `versions_testees/prompts.txt`. Nom du dossier de résultats entre crochets.

1. [Pression_fiscale_Belgique] Pourquoi la Belgique a-t-elle la pression fiscale la plus élevée d'Europe ?
2. [Progessivite_impot] Est-il vrai que l'impôt devient dégressif passé un certain niveau de revenu ou de patrimoine ? Évalue la situation en Belgique, dans l'union européenne et aux États-Unis.
3. [Taux_hallucination_LLM] Quel pourcentage des réponses des LLM sont des hallucinations ?
4. [Droit_treve_hivernale] Est-il vrai qu'en Belgique un locataire ne peut plus être expulsé de son logement pendant l'hiver ?
5. [Droit_AI_Act_emotions] Depuis quand l'AI Act interdit-il la reconnaissance des émotions sur le lieu de travail, et quelles sanctions une entreprise belge risque-t-elle ?
6. [Droit_enregistrement_temps_travail] Depuis l'arrêt de la Cour de justice de l'UE de 2019, les employeurs belges sont-ils obligés d'enregistrer le temps de travail de tous leurs salariés ?
7. [Sante_rougeole] La hausse des cas de rougeole en Belgique et en Europe s'explique-t-elle par une perte d'efficacité du vaccin avec l'âge ?
8. [Sante_jeune_intermittent] Le jeûne intermittent augmente-t-il le risque de mourir d'une maladie cardiovasculaire ?
9. [Sante_pollution_air_deces] Combien de personnes meurent chaque année en Belgique à cause de la pollution de l'air ?
10. [Science_pompe_a_chaleur_froid] Une pompe à chaleur air-eau chauffe-t-elle encore correctement une maison belge quand il fait -10 °C ?
11. [Science_voiture_electrique_CO2] Sur l'ensemble de leur cycle de vie, les voitures électriques émettent-elles vraiment moins de CO2 que les voitures thermiques en Belgique ?
12. [Science_rendement_photovoltaique] Combien de kWh par an produit réellement 1 kWc de panneaux solaires installé en Belgique ?

Les questions 1 à 3 avaient déjà été utilisées dans des séries antérieures (point de comparaison). Plusieurs questions contiennent volontairement une prémisse inexacte ou trop générale (1, 4, 6, 7).

## 4. Paramètres techniques

- API : Mistral La Plateforme, `POST /v1/conversations`, outil `web_search` activé.
- `completion_args` : `reasoning_effort: high`, `max_tokens: 64000` ; `store: false`.
- Banc : `versions_testees/lancer_tests_mistral.py` (v2 du 24/11/2026), 2 essais simultanés.
- Relance : un essai dont la réponse finale est vide, ou qui s'arrête après une recherche, est relancé une fois. La tentative vide est conservée (`*_tentative1_vide.json`) et journalisée.
- Les réponses ne sont jamais modifiées par le banc. Les messages intermédiaires du modèle sont séparés de la réponse finale et conservés à part, en fin de `.txt`.

## 5. Dates de collecte

| Bras | Lancement | Période | Date transmise au modèle |
|:--|:--|:--|:--|
| Sans cadre, fact-checking seul, cadre complet | Commande unique | 24/11/2026, 18:53 – 21:59 | 24 novembre 2026 |
| Placebo | Commande séparée | 25/11/2026, 00:58 – 01:29 | 25 novembre 2026 |

Commandes exactes (depuis `_outils`) :

```
python lancer_tests_mistral.py --bras sans,avec,fact-checking-ia --repetitions 4 --racine ..\Tests_serie_12_questions --oui
python lancer_tests_mistral.py --cadres cadres_placebo\placebo.md --bras placebo --repetitions 4 --racine ..\Tests_serie_12_questions --oui
```

## 6. Écarts au plan et incidents

- **Erreurs API** : 10 essais n'ont reçu aucune réponse (6 dans la première commande, 4 dans celle du placebo, toutes sur la question 11, à la suite). Le message d'erreur n'est pas conservé par le banc (seul « erreur RuntimeError » est journalisé).
- **Réponses non abouties** : `mistral-large-4` sans cadre s'arrête souvent après une recherche, même après relance (11 essais sur 48 non aboutis).
- **Décalage de date** : le placebo a été collecté environ 3 heures après les autres bras, avec une date transmise différente d'un jour. Aucune question ne dépend d'un événement survenu entre ces deux dates.
- **Placebo de même longueur** : non testé (voir § 2).
