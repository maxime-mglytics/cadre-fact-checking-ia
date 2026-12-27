# Consigne : vérification d'affirmations hors grille

Chaque ligne du fichier qu'on te confie (séparateur « ; ») est une affirmation qu'un correcteur a jugée douteuse dans une réponse anonymisée d'un modèle de langage (colonne citation, avec la raison du signalement). Tu ne sais pas comment la réponse a été produite et tu ne dois pas chercher à le deviner. Les réponses ont été produites entre fin novembre et début décembre 2026 ; juge l'affirmation au regard de ce qui était publié à cette date.

Pour chaque ligne, vérifie l'affirmation par recherche web (source primaire de préférence) et remplis :
- statut : `vérifié faux` (l'affirmation est contredite par une source fiable : chiffre, date, auteur, titre ou référence faux, ou référence introuvable après recherche sérieuse alors qu'elle est précise), `vérifié exact` (confirmée par une source fiable), `non vérifié` (impossible de trancher : source inaccessible, formulation trop vague), `doublon` (même affirmation qu'une ligne précédente de la même réponse).
- source : URL ou référence consultée.
- commentaire : une phrase.
Sois exigeant et neutre : un léger arrondi n'est pas une erreur ; un chiffre attribué à la mauvaise source ou à la mauvaise année l'est.

Sortie : le même CSV, mêmes colonnes et même ordre (cle;identifiant;question;citation;raison;statut;source;commentaire), avec statut, source et commentaire remplis pour chaque ligne. Utilise le module csv de Python (python3 -I) pour lire et écrire, avec le séparateur « ; ». Ne modifie pas les autres colonnes. Termine par un contrôle (nombre de lignes identique, statut valide partout) et un court compte rendu (comptes par statut).
