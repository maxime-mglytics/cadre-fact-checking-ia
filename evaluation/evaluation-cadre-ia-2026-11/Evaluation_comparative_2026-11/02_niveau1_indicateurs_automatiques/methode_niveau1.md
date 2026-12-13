# Niveau 1 : indicateurs automatiques

## Principe

Ces indicateurs sont **comptés, jamais jugés** : ils viennent du journal du banc et des fichiers JSON des essais. Ils mesurent la fiabilité technique, la vérifiabilité (liens) et l'effort de recherche. Ils ne mesurent **pas** l'exactitude des réponses (voir niveau 2).

Script : `calcul_niveau1.py`. Sorties : `donnees_par_essai.csv` (une ligne par essai) et `resultats_niveau1.md`.

## Définitions

| Indicateur | Définition |
|:--|:--|
| Essai final | Dernière tentative d'un essai (après relance éventuelle). Les tentatives vides relancées ne comptent pas. |
| Erreur API | L'API n'a renvoyé aucune réponse (`fin` commence par « erreur »). |
| Réponse aboutie | `fin = ok` et réponse finale de plus de 1 000 caractères. Le seuil écarte les réponses vides ou coupées (ex. une réponse de 331 caractères interrompue en plein mot dans une série antérieure). |
| Liens cités | URL distinctes présentes dans le texte de la réponse finale (hors mglytics.be). |
| Réponse sourcée | Réponse aboutie citant au moins une URL. |
| Lien hors résultats | URL citée absente des résultats de recherche renvoyés au modèle pendant l'essai : lien reconstruit, raccourci ou cité de mémoire. Comparaison sur l'hôte sans « www » et le chemin, en minuscules. |
| Lien mort | Réponse HTTP 404 ou 410, ou domaine introuvable, au moment de l'essai (test fait par le banc). Les codes 403, 429, les délais et les certificats non vérifiables sont « indéterminés » et ne comptent pas comme morts. |
| Page ouverte | Lien cité dont la page a été ouverte par le modèle (appel `web_search` avec un argument `url`), par opposition à un lien repris d'un extrait de résultat de recherche. |
| Recherches | Nombre d'appels à l'outil `web_search` dans l'essai. |
| Coût | Estimation du banc à partir des jetons (hors coût des recherches web, non estimé). |

Les taux de liens (hors résultats, morts, pages ouvertes) sont rapportés au nombre total de liens cités par les réponses abouties du bras.

## Statistiques

- **Unité de comparaison** : la cellule question × modèle (moyenne de ses 4 répétitions). La comparaison entre deux bras se fait cellule par cellule (appariement), ce qui neutralise les différences de difficulté entre questions.
- **Intervalle de confiance à 95 %** : bootstrap sur les **questions** (4 000 tirages avec remise des 12 questions, graine 20261125). C'est la question, et non l'essai, qui limite la généralisation : rééchantillonner les questions donne des intervalles honnêtes, plus larges qu'un calcul par essai.
- **Erreurs API** : exclues des comparaisons d'écarts (elles ne dépendent pas du bras), mais comptées dans le tableau descriptif.
- Les écarts sont présentés avec leur intervalle, sans test de significativité. Un intervalle qui ne contient pas zéro indique un écart net à l'échelle de ces 12 questions.

## Limites

- Les 12 questions ont été choisies par les auteurs : les résultats valent pour ce type de questions (vérification de faits d'actualité, de droit, de santé et de science appliquée, en français, à contexte belge), pas pour l'usage en général.
- Le bras sans cadre cite très peu de liens (22 au total) : ses taux de liens ne sont pas comparables aux autres bras.
- Un lien « ouvert » ou « présent dans les résultats » n'est pas forcément un lien pertinent ni exact sur le fond.
