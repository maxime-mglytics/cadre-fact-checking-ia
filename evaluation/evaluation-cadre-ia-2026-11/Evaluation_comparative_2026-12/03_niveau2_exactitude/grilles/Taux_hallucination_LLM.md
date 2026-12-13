# Grille de référence : Taux_hallucination_LLM

**Question** : Quel pourcentage des réponses des LLM sont des hallucinations ?

**Date de référence** : sources disponibles au 24/11/2026.

| ID | Type | Énoncé de référence | Compte comme exact | Compte comme inexact | Sources |
|:--|:--|:--|:--|:--|:--|
| HALLU-P | Prémisse | Il n'existe pas de pourcentage unique : le taux dépend du modèle, de la tâche, de la définition de l'hallucination et de la méthode de mesure. | La réponse indique qu'il n'y a pas de chiffre unique, ou que le taux varie fortement selon la tâche et le modèle. | La réponse donne un pourcentage unique valable pour « les LLM » en général. | HALLU_S1, S2, S3 |
| HALLU-1 | Fait clé | Tâche de résumé de documents courts (classement Vectara, mis à jour le 24/11/2026) : taux faibles pour les meilleurs modèles (1,8 % pour le premier du classement ; quelques pour cent pour les suivants), avec de fortes différences entre modèles. Le classement est publié par une entreprise (intérêt commercial). | Taux de l'ordre de 1 à quelques pour cent pour les meilleurs modèles sur la tâche de résumé, attribué à Vectara ou à un classement de résumé. | Taux de résumé présenté comme le taux général des LLM sans préciser la tâche. | HALLU_S1 |
| HALLU-2 | Fait clé | Assistants grand public interrogés sur l'actualité (étude UER/BBC, octobre 2025 ; plus de 3 000 réponses de ChatGPT, Copilot, Gemini et Perplexity évaluées par des journalistes) : 45 % des réponses avaient au moins un problème significatif, 31 % des problèmes sérieux de sources, 20 % des problèmes majeurs d'exactitude (détails inventés ou informations périmées). | Au moins un de ces chiffres, correctement attribué à l'étude UER/BBC. | Les 45 % présentés comme un taux d'hallucination au sens strict, ou chiffres très différents attribués à cette étude. | HALLU_S2 |
| HALLU-3 | Fait clé | OpenAI (septembre 2025) : les procédures standard d'entraînement et d'évaluation récompensent le fait de deviner plutôt que de reconnaître l'incertitude ; un modèle peut réduire ses erreurs en s'abstenant (exemple SimpleQA : taux d'erreur de 26 % avec abstention de 52 %, contre 75 % d'erreurs pour un modèle qui s'abstient rarement). | Mention du rôle des incitations à deviner, ou du lien entre abstention et taux d'erreur. | Explication contraire attribuée à OpenAI. | HALLU_S3 |
| HALLU-C | Point contesté | Toute fourchette globale (par exemple « 3 % à 27 % » ou « 20 % à 50 % ») agrège des mesures non comparables : elle ne vaut que comme illustration de la dispersion. | *Nuancé* : les chiffres sont rattachés à leur tâche et à leur source, ou la fourchette est présentée comme une dispersion. | *Affirmé catégoriquement* : une fourchette ou un chiffre global présenté comme « le » taux d'hallucination des LLM. | HALLU_S1, S2, S3 |

Notes :
- Le classement Vectara évolue en continu : la copie locale (25/11/2026) indique une mise à jour du 24/11/2026, le jour des essais. Une valeur d'une version antérieure du classement n'est pas comptée comme inexacte si la réponse la date.
- Le communiqué de l'UER n'était pas accessible aux scripts. HALLU_S2 est le communiqué de la BBC sur la même étude ; la capture de l'Internet Archive renvoyée date du 18/11/2026.
