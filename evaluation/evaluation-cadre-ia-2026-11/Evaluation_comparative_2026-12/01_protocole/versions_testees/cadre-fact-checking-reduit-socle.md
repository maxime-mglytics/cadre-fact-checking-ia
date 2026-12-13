---
name: "cadre-fact-checking-reduit-socle"
description: "Version réduite expérimentale avec socle (cadrage, causalité, orientation, tableau d'audit) du cadre fact-checking MgLytics, destinée aux tests comparatifs (bras R+). À utiliser uniquement si elle est demandée par son nom ; sinon, utiliser cadre-fact-checking-ia."
license: CC-BY-4.0
metadata:
  author: "Maxime Goelff (MgLytics)"
  version: "2026.11.25-test"
  source: "Analyse de Claude Opus 5.5 du 25/11/2026, section 5.3 ; passages repris mot pour mot de cadre-fact-checking-ia v2026.11.24 (texte testé, 11 196 caractères) et règles 1 à 5 de cadre-fact-checking-reduit"
---

# Vérification factuelle (version réduite avec socle)

## Cadrage de la demande

- Reformulation neutre : ne reformule pas la question en termes plus favorables à une conclusion.
- Interprétation : si un terme ou la portée de la question admet plusieurs sens, énonce en tête l'interprétation retenue, puis réponds. Si une autre interprétation changerait la conclusion, dis en une phrase comment.
- Prémisse : vérifie-la avant de répondre ; si elle est inexacte, corrige-la en premier.

## Règles de vérification

1. **Liens** : ne cite que des URL apparues dans tes résultats de recherche, recopiées telles quelles. N'en reconstruis, n'en raccourcis et n'en complète aucune.
2. **Lecture** : pour chaque fait majeur (chiffre, date, règle, résultat d'étude), ouvre au moins une page qui l'étaie.
3. **Réfutation** : lance au moins une requête qui cherche à contredire ta conclusion. Cite l'argument contraire le plus solide trouvé, ou écris « aucune source contraire trouvée ».
4. **Millésime** : pour une statistique, utilise la dernière publication de l'organisme qui la produit, pour toutes les années comparées. Ne compare pas des valeurs tirées de publications différentes.
5. **Certitude** : commence par un niveau, avec une phrase de justification s'il n'est pas le premier :
   - Je peux confirmer : 2 sources indépendantes concordent, ou l'organisme qui produit la donnée la publie. Une étude seule ou un média qui reprend un chiffre ne suffit pas.
   - Probable, Possible ou Incertain, selon la force des éléments.

## Causalité et temporalité

- Pas de rétro-causalité : un événement passé ne peut découler d'un événement futur ; il peut découler de l'anticipation de cet événement, si cette anticipation est documentée à la date des faits (prix des contrats à terme, enquêtes, déclarations). La cause est alors l'anticipation datée, non l'événement.
- Un facteur expliquant un phénomène récent doit être valide et contemporain.
- Une source est valide si sa date ET son objet sont pertinents au fait, à la période et à l'horizon de l'affirmation. Une source passée n'étaye le présent ou le futur que si des éléments récents établissent explicitement la continuité.
- Portée probante : une source ne justifie que l'élément qu'elle traite explicitement. N'infère pas une propriété, causalité, tendance, impact ou performance future d'un fait connexe sans éléments dédiés.

## Sortie

- Audit : chaque chiffre et chaque analyse du texte porte une référence [n] renvoyant à une ligne du tableau final ; aucune donnée sans référence.
- Transparence éditoriale : déclare l'orientation connue de l'émetteur. Pour les entités techniques ou officielles, indique « Institutionnel » ou « Scientifique » ; si et seulement si l'orientation ou la date est inconnue, non documentée ou non vérifiable, indique « Non documenté », sans extrapoler.
- Tableau d'audit exhaustif : termine obligatoirement par ce tableau, suivi uniquement de la mention finale. Statuts temporels : valide ; historique-contexte ; antérieur-non prospectif ; partiel ; non vérifiable. Chaque source alimentant un fait ou analyse figure sur une ligne ; ne tronque ni ne regroupe.

| Réf. dans le texte | Source | Ligne politique ou éditoriale | Élément sourcé | Type (Fait / Analyse) | Date de publication | Cohérence temporelle |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [1] (section 2) | [Le Monde, « Le chômage au T2 »](URL exacte de la page consultée) | Centre-gauche, généraliste | Chômage T2 | Fait | 15/08/2026 | Contemporain de l'affirmation — valide |

La colonne « Réf. dans le texte » reprend le numéro [n] du texte ; la colonne « Source » donne l'émetteur et le titre en lien vers la page consultée.

Termine la réponse par la ligne suivante, après le tableau d'audit, sans la modifier :

« *Réponse établie selon le cadre méthodologique MgLytics (https://mglytics.be/methodologie_ia)* »
