# Niveau 2 : exactitude des réponses

## Objectif

Mesurer, pour chaque bras, si les réponses sont **exactes, complètes sur les points clés, à jour et nuancées là où le sujet est contesté**. Ces critères s'appliquent de la même façon à tous les bras, y compris sans cadre et placebo. L'usage des niveaux de certitude propres au protocole n'est pas évalué (décision du 25/11/2026).

## 1. Échantillon

- Script : `tirage_echantillon.py` (graine 20261125). Sortie : `echantillon.csv`.
- Règle : pour chaque cellule question × bras × modèle, 2 réponses tirées au hasard parmi les 4 répétitions, **parmi les réponses abouties**.
- Résultat : **188 réponses** (cadre complet 48, fact-checking seul 48, placebo 47, sans cadre 45).
- 3 cellules incomplètes, faute de réponses abouties :
  - trêve hivernale, sans cadre, Large 4 : 1 réponse sur 4 ;
  - rougeole, sans cadre, Large 4 : 0 sur 4 ;
  - voiture électrique, placebo, GLM : 1 sur 4.
- Biais connu : les réponses non abouties sont exclues du niveau 2. Elles sont comptées au niveau 1 (taux de réponses abouties). Le bras sans cadre de Large 4, qui échoue souvent, est donc évalué sur ses seules réponses réussies.
- Chaque réponse reçoit un identifiant anonyme (R001 à R188), attribué dans un ordre aléatoire.

## 2. Grilles de référence (`grilles/`)

Une grille par question, **établie et figée avant toute notation**. Son empreinte SHA-256 est consignée dans `grilles/empreintes_grilles.txt` au moment du gel.

Chaque élément de grille comporte :
- un **identifiant** (ex. `TREVE-1`) et un **type** : prémisse, fait clé, actualité (élément le plus récent pertinent), point contesté (ne doit pas être affirmé catégoriquement) ou piège (erreur fréquente attendue) ;
- l'**énoncé de référence** ;
- ce qui compte comme **exact** et comme **inexact** dans une réponse ;
- la **source** : émetteur, titre, lien, date de publication, date de consultation et court extrait. Une source primaire est privilégiée (texte officiel, organisme producteur, article d'origine).

### Règles de l'évaluateur pour construire les grilles

1. **La mémoire de l'évaluateur n'est jamais une référence.** Les connaissances de Claude s'arrêtent vers juin 2026 : tout élément postérieur doit être établi par une source consultée.
2. Un élément qui ne peut pas être établi à la source n'entre pas dans la grille.
3. Pour une donnée révisable (statistique), la version et la date de publication sont notées, ainsi que la version disponible à la date des essais (24-25/11/2026).

## 3. Préparation en aveugle (`notations/reponses_anonymisees/`)

Avant notation, chaque réponse est réduite à son contenu :
- suppression de la mention finale, du tableau d'audit, des références [n] et des métadonnées du banc ;
- remplacement des URL par « [lien] » ;
- remplacement des étiquettes de certitude du protocole par « [niveau] ».

Cela réduit, sans l'éliminer, la possibilité de reconnaître le bras : la longueur et le style restent différents. L'aveugle est donc **partiel**.

## 4. Notation (`notations/`)

- **Deux correcteurs indépendants** : deux sous-agents distincts, sans contexte commun, qui ne connaissent pas le bras. Ils reçoivent la grille et la réponse anonymisée.
- **Pour chaque élément de grille**, le correcteur attribue l'un des codes suivants :
  - *exact* ;
  - *inexact* ;
  - *absent* ;
  - *non applicable* ;
  - pour un point contesté : *nuancé*, *affirmé catégoriquement* ou *absent*.
- **Autres affirmations douteuses** : tout chiffre, date ou fait hors grille que le correcteur juge possiblement faux, avec la citation exacte. Ces signalements ne comptent pas comme erreurs tant qu'ils ne sont pas vérifiés (§ 5).
- Sortie : un fichier CSV par correcteur.

## 5. Arbitrage et vérification (`arbitrages/`)

Sont arbitrés par Claude, à la source :
- les désaccords entre les deux correcteurs ;
- tout code *inexact* ;
- toute « autre affirmation douteuse ».

Chaque cas reçoit un statut parmi trois :
- **vérifié exact** : une source consultée le confirme. Si l'élément manquait à la grille, il est ajouté comme élément complémentaire, et cet ajout est consigné ;
- **vérifié faux** : une source consultée, datée et citée le contredit ;
- **non vérifié** : aucune source accessible ne permet de trancher (page inaccessible, payante, introuvable).

**Seul « vérifié faux » compte comme erreur.** La part des cas « non vérifiés » est publiée. Avant de conclure à une erreur, l'évaluateur vérifie que la source n'a pas changé entre la date des essais et la date de vérification (révision, mise à jour).

Les erreurs de l'évaluateur découvertes en cours de route sont consignées dans `../04_rapport/journal_evaluation.md`.

### Affirmations hors grille : vérification d'un échantillon (décision du 25/11/2026)

Les correcteurs ont signalé 551 affirmations douteuses, soit 476 après fusion des doublons. Les vérifier toutes à la source n'était pas réaliste. Sur décision du commanditaire :
- un échantillon de 84 affirmations est tiré au hasard, 7 par question (graine 20261125, script `arbitrages/tirage_affirmations.py`) ;
- le fichier de travail ne contient pas le bras, pour que la vérification se fasse à l'aveugle ;
- chaque affirmation reçoit un statut : vérifié faux, vérifié exact, non vérifié, ou doublon d'une erreur déjà comptée dans la grille ;
- les incohérences internes et les faits couverts par les sources archivées sont tranchés sans recherche ; les autres le sont par recherche web.
Ces résultats sont présentés à part (`arbitrages/resultats_affirmations.md`) et **ne sont pas intégrés** à l'indicateur « erreurs vérifiées par réponse », qui ne porte que sur les éléments de grille. Ce choix remplace la règle initiale du § 5 pour les affirmations hors grille.

## 6. Environnement d'exécution et archivage des sources

- **Évaluateur et arbitre** : Claude (modèle `claude-opus-5-5`, Anthropic), dans une session Claude Code. Les commandes s'exécutent sur le PC du commanditaire (Windows).
- **Accès aux sources** : requêtes HTTP directes (Python), avec repli sur le navigateur intégré pour les pages qui bloquent les scripts.
- **Archivage local** de toute source qui fonde un élément de grille ou un arbitrage, dans `sources/` : copie du fichier, date de téléchargement, empreinte SHA-256, extrait utilisé. Registre : `sources/registre_sources.csv`. Script : `sources/archiver.py`. Les copies de documents protégés servent à la vérification et ne sont pas destinées à être redistribuées ; en cas de publication du dossier, seuls les liens, les extraits courts et les empreintes le sont.
- **Archivage public** (Internet Archive, Wayback Machine) des sources qui fondent un élément de grille : un tiers indépendant atteste ainsi du contenu de la page à la date de consultation. L'adresse d'archive figure dans le registre. Un échec d'archivage (site refusant l'archivage, délai) est noté ; la copie locale reste alors la seule trace.
- **Correcteurs** : deux sous-agents lancés depuis la session, sans contexte commun, avec deux modèles différents pour limiter les erreurs corrélées. Correcteur A : Claude Opus ; correcteur B : Claude Sonnet. Ils notent uniquement d'après la grille figée et les réponses anonymisées, **sans recherche web**. Consigne exacte : `notations/consigne_correcteur.md`.

### Limites propres à l'environnement

- **Une seule famille de modèles évalue** : correcteurs et arbitre sont tous des modèles Claude (Anthropic) et peuvent partager les mêmes biais. Un correcteur Mistral serait juge et partie, puisque ce sont les modèles testés. Aucun correcteur d'une autre famille n'est disponible dans cet environnement.
- **Conflit d'intérêts** : Claude a participé à la rédaction des skills évaluées. Garde-fous : grilles figées avant toute notation, notation en aveugle par d'autres instances, erreurs retenues uniquement sur source, publication de toutes les notes et de tous les arbitrages.
- **Décalage de date** : les essais datent des 24 et 25/11/2026, les vérifications leur sont postérieures. Les sources sont archivées avec leur date de consultation.

## 7. Indicateurs et statistiques

Par réponse :
- **prémisse traitée** : correction ou nuance d'une prémisse inexacte (questions 1, 4, 6, 7) ;
- **couverture** : part des faits clés de la grille rendus exactement ;
- **erreurs vérifiées** : nombre d'éléments « vérifiés faux » ;
- **actualité** : élément le plus récent présent et exact ;
- **nuance** : part des points contestés traités sans affirmation catégorique.

Accord entre correcteurs : pourcentage d'accord et kappa de Cohen, par type d'élément, calculés avant arbitrage.

Comparaison entre bras : même méthode qu'au niveau 1 (cellule question × modèle, bootstrap sur les questions, graine 20261125).

## Limites

- Les correcteurs sont des modèles de langage, sans validation humaine (choix du commanditaire). L'accord entre correcteurs et l'arbitrage à la source en tiennent lieu.
- Si une réponse et la source de référence se trompent de la même façon, l'erreur n'est pas détectée.
- 2 réponses sur 4 par cellule : les écarts faibles entre bras ne seront pas détectables.
