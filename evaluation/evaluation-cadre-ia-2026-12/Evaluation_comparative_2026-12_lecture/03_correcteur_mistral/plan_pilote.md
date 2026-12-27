# Plan du pilote : un correcteur Mistral en complément des correcteurs Claude

**Statut : validé par Maxime Goelff le 02/12/2026 (« Oui, fige et lance »), seuils retenus tels que proposés, et figé le même jour avant le premier appel** (empreintes : `../01_protocole/empreintes_sha256.txt`). Lancement accordé le même jour, coût annoncé : 142 notations, environ 1 à 4 $.

## 1. Objet

Les réponses sont notées par deux correcteurs Claude (Opus et Sonnet), de la même famille que le modèle qui a aidé à écrire le cadre : c'est une limite publiée de l'évaluation. Le pilote mesure ce qu'apporte un correcteur d'une autre famille, Mistral Large 4.

**Principe convenu avec Maxime (02/12/2026)** : le correcteur Mistral **complète** la notation Claude, il ne la remplace pas. Le résultat de référence reste celui des correcteurs Claude après arbitrage ; la notation Mistral est une analyse de robustesse, publiée à côté.

## 2. Conflits d'intérêt

- **Mistral** note pour moitié les réponses de son propre modèle (Large 4). Mais l'évaluation compare des consignes à modèle égal : une indulgence envers Large 4 pèserait sur tous ses bras et changerait peu les écarts entre consignes. Elle se mesure (§ 4, indice d'autopréférence), puisque l'autre moitié des réponses vient de GLM 5.3.
- **Claude** a aidé à écrire le cadre : c'est le conflit qui pèse sur les comparaisons entre consignes. Mistral n'a aucun intérêt dans le cadre ; c'est précisément ce qu'il apporte.
- **Aveugle partiel** : les réponses sont anonymisées (bras et modèle retirés), mais un correcteur peut reconnaître un style, y compris celui de son propre modèle.

## 3. Matériel et méthode

- **Réponses** : les 142 réponses anonymisées du niveau 2 du test A (R+ et FC ; A001 à A142), déjà notées par Claude A et B et arbitrées. Le pilote ne coûte donc aucune nouvelle collecte, et son résultat se compare directement au résultat publié.
- **Grilles et consigne** : celles du test A, sans modification (`Evaluation_comparative_2026-12/03_niveau2_exactitude/`). Seul ajout : un paragraphe d'adaptation qui remplace la section « Format de sortie » (sortie JSON au lieu de fichiers), visible dans `correcteur_mistral.py`.
- **Correcteur** : `mistral-large-4`, API Conversations, **sans recherche web** (règle 1 de la consigne), `reasoning_effort: high`, `store: false`.
- **Différence avec les correcteurs Claude** : chaque réponse est notée seule, et non par lot de 12 réponses d'une même question. C'est plus sûr pour la forme de la sortie et évite qu'une réponse influence la notation d'une autre ; l'écart de procédure est signalé dans les résultats.
- **Aveugle** : le script ne lit jamais `echantillon.csv` (bras et modèle). Il retrouve la question de chaque réponse par son texte.
- **Contrôles** : chaque sortie est validée (tous les éléments de la grille, une seule fois, codes autorisés). Une sortie invalide ou une erreur API est relancée une fois ; tout est conservé (`_brut/`, `_journal_correcteur.csv`).
- **Coût estimé** (simulation, `simulation_pilote.txt`) : environ **1 à 4 $**, jetons seuls (aucune recherche), relances en plus.

Commandes (depuis ce dossier) :

```
python -I correcteur_mistral.py --simulation
python -I correcteur_mistral.py --sortie pilote_test_A/correcteur_M
python -I accord_mistral.py --notations pilote_test_A/correcteur_M --sortie pilote_test_A --tirage
```

## 4. Analyse (`accord_mistral.py`)

1. **Accord sur les codes de grille** : pourcentage et kappa de Cohen pour Claude A – Mistral, Claude B – Mistral et code final Claude – Mistral, à comparer à l'accord Claude A – Claude B (98 %, kappa 0,92).
2. **Couverture des faits clés** par bras et modèle, selon Claude (final) et selon Mistral.
3. **Écart R+ − FC sur la couverture** selon chaque correcteur. Référence publiée : −3,7 points [−6,3 ; −1,1].
4. **Indice d'autopréférence** : (Mistral − Claude) sur les réponses de Large 4, moins (Mistral − Claude) sur celles de GLM, en points de couverture, IC 95 % par bootstrap sur les questions.
5. **Arbitrage d'un échantillon de désaccords** Claude – Mistral (30 au plus, tirés au hasard, graine 20261125) : à l'aveugle (l'arbitre voit « code 1 » et « code 2 », dans un ordre tiré au hasard, sans savoir lequel vient de Claude), à la source archivée, avec la citation du passage. La clé n'est lue qu'après l'arbitrage. Ce taux dit lequel des deux correcteurs se trompe le plus souvent quand ils divergent.

Le script a été essayé avec une API simulée qui renvoie les codes de Claude A : il retrouve exactement l'écart publié R+ − FC (−3,7 points [−6,3 ; −1,1]) avec les codes finals Claude, et un accord parfait entre Claude A et le « Mistral » simulé.

## 5. Synthèse entre Claude et Mistral (règles fixées avant la notation)

1. **Personne ne tranche librement.** Les calculs sont faits par script.
2. **Conclusion robuste** : elle tient avec la notation Claude et avec la notation Mistral. **Conclusion fragile** : elle change de verdict selon le correcteur ; les deux résultats sont alors publiés, et la conclusion est marquée « dépend du correcteur ».
3. **Désaccords** : arbitrés à la source, à l'aveugle, avec la citation du passage, pour que chacun puisse vérifier. L'arbitre reste Claude (session Claude Code), ce qui laisse un conflit résiduel : d'où l'aveugle et la citation.
4. **Contrôle humain** : Maxime vérifie un échantillon des arbitrages, en priorité sur les deux questions de finances publiques (pression fiscale, progressivité), puis valide la synthèse.

## 6. Suite selon le résultat (proposition)

| Résultat du pilote | Proposition |
|:--|:--|
| Accord Claude final – Mistral avec un kappa ≥ 0,80, et indice d'autopréférence dont l'IC contient 0 | Ajouter Mistral comme troisième correcteur au niveau 2 du test de décembre, en complément |
| Kappa < 0,80, ou autopréférence nette | Ne pas l'ajouter en l'état ; publier le pilote comme une limite mesurée |

Le seuil de 0,80 est une proposition (accord « fort » au sens usuel) ; l'accord entre les deux Claude était de 0,92.

## 7. Écarts au plan

- **02/12/2026, nouvelle notation de trois réponses** (décision de Maxime Goelff, « Relance, en consignant »). Après le passage prévu (une notation et une relance), trois réponses restaient sans notation valide : A018 et A050 (deux erreurs HTTP 520 de l'API), A053 (JSON illisible, puis erreur HTTP 520). Les erreurs 520 viennent du serveur et non de la réponse notée. Ces trois réponses sont soumises une nouvelle fois avec la même commande et les mêmes paramètres (une notation, une relance), pour environ 0,07 $. Le journal garde toutes les tentatives. Les résultats sur 139 réponses, calculés avant cette nouvelle notation, sont conservés dans `pilote_test_A/resultats_pilote_139.md`. Le tirage des désaccords est refait sur les 142 réponses avant tout arbitrage : comme il y a moins de 30 désaccords, l'échantillon les contient tous.
