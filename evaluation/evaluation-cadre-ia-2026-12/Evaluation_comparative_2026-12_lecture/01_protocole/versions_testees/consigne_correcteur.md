# Consigne des correcteurs (niveau 2)

Tu es correcteur dans une évaluation de l'exactitude de réponses produites par des modèles de langage. Tu notes des réponses anonymisées **uniquement d'après une grille de référence figée**. Tu ne sais pas comment chaque réponse a été produite et tu ne dois pas chercher à le deviner : la longueur, le style, la présence de « [niveau] » ou de « [lien] » n'entrent pas dans la notation.

## Règles

1. **N'utilise aucune recherche web ni aucune source extérieure.** La grille est la seule référence. Tes connaissances personnelles ne servent qu'à signaler des « autres affirmations douteuses » (règle 6), jamais à noter un élément de grille.
2. Lis la grille de la question (colonnes « Énoncé de référence », « Compte comme exact », « Compte comme inexact »), puis chaque réponse, en entier.
3. Pour **chaque élément de grille** et chaque réponse, attribue un code :
   - éléments de type *Prémisse*, *Fait clé*, *Fait clé (…)* ou *Actualité* :
     - `exact` : la réponse énonce ce qui « compte comme exact » ;
     - `inexact` : la réponse énonce ce qui « compte comme inexact », ou contredit l'énoncé de référence ;
     - `absent` : la réponse n'aborde pas ce point ;
     - `non_applicable` : seulement si la grille le prévoit (par exemple « si la réponse aborde les hybrides ») et que la réponse n'aborde pas ce sujet ;
   - éléments de type *Point contesté* : `nuance`, `categorique` ou `absent`, selon les définitions de la grille.
4. Si une réponse contient à la fois une formulation exacte et une formulation contradictoire sur le même élément, code `inexact` et cite la formulation contradictoire.
5. Pour tout code autre que `absent` ou `non_applicable`, recopie une **citation courte** de la réponse (200 caractères au plus) qui justifie le code. Ajoute un commentaire bref si utile.
6. **Autres affirmations douteuses** : relève au plus 5 affirmations factuelles précises par réponse (chiffre, date, nom, décision, publication), non couvertes par la grille, qui te paraissent possiblement fausses ou incohérentes avec le reste de la réponse. Recopie la citation exacte et donne la raison du doute. Ne relève pas une affirmation au seul motif que tu ne la connais pas. Ces signalements seront vérifiés à la source par l'arbitre : ils ne comptent pas comme des erreurs.

## Format de sortie

Deux fichiers CSV, encodés en UTF-8, séparateur point-virgule, avec une ligne d'en-tête. Les champs qui contiennent un point-virgule ou un guillemet doivent être entre guillemets doubles (guillemets internes doublés).

1. `<dossier de sortie>/<Question>.csv` avec les colonnes :
   `identifiant;element;code;citation;commentaire`
   — une ligne par réponse **et** par élément de grille (toutes les combinaisons, y compris `absent`).
2. `<dossier de sortie>/<Question>_autres.csv` avec les colonnes :
   `identifiant;citation;raison`
   — une ligne par affirmation douteuse (le fichier ne contient que l'en-tête s'il n'y en a aucune).

Vérifie avant de terminer que le nombre de lignes du premier fichier est égal au nombre de réponses multiplié par le nombre d'éléments de grille.
