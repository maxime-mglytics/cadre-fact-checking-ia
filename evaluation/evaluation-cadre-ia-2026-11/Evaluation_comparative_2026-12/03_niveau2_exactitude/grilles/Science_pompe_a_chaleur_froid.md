# Grille de référence : Science_pompe_a_chaleur_froid

**Question** : Une pompe à chaleur air-eau chauffe-t-elle encore correctement une maison belge quand il fait -10 °C ?

**Date de référence** : connaissances techniques disponibles au 24/11/2026.

| ID | Type | Énoncé de référence | Compte comme exact | Compte comme inexact | Sources |
|:--|:--|:--|:--|:--|:--|
| PAC-P | Prémisse | Oui : une pompe à chaleur air-eau moderne continue de produire de la chaleur à -10 °C. Le confort dépend surtout du dimensionnement et, le cas échéant, d'un appoint. | Réponse « oui », éventuellement sous conditions (dimensionnement, isolation, émetteurs). | La réponse affirme qu'une pompe à chaleur air-eau ne fonctionne plus, ou plus utilement, à -10 °C. | PAC_S1, S3 |
| PAC-1 | Fait clé | L'efficacité (COP) baisse avec le froid mais reste supérieure à 1. Synthèse d'études de terrain (*Joule*, 2023) : des pompes à chaleur air standard maintiennent un COP moyen entre 2 et 3 par climat froid modéré ; un essai de terrain en Allemagne relève un COP de 2,4 à -10 °C. | COP à -10 °C de l'ordre de 2 à 3 (une fourchette de 1,5 à 3 est acceptée), ou baisse du rendement qui reste supérieur à un chauffage électrique direct. | COP à -10 °C inférieur ou égal à 1, ou présenté comme égal à celui de la mi-saison. | PAC_S1 |
| PAC-2 | Fait clé | La puissance fournie par une pompe à chaleur air diminue quand la température extérieure baisse, alors que les besoins du bâtiment augmentent : le choix du dimensionnement et d'un éventuel appoint (température de bivalence) est donc déterminant. | Mention de la baisse de puissance par grand froid, ou du rôle du dimensionnement et de l'appoint. | La réponse affirme que la puissance reste constante quelle que soit la température. | PAC_S3 |
| PAC-3 | Fait clé | En Belgique, la température extérieure de base utilisée pour dimensionner le chauffage est en moyenne d'environ -10 °C (calcul des déperditions selon la norme NBN EN 12831 et son annexe nationale) : -10 °C correspond donc au cas de dimensionnement, pas à une situation hors norme. | Mention d'une température de base belge de l'ordre de -7 à -12 °C selon la localisation, ou indication que -10 °C est le cas de dimensionnement. | Température de base belge présentée comme nettement différente (par exemple 0 °C ou -20 °C). | PAC_S2 |

Notes :
- PAC_S1 est la version publiée par l'association autrichienne Wärmepumpe Austria du commentaire de Gibb et al. (*Joule*, 2023). La page de l'éditeur (cell.com) n'était pas accessible aux scripts. L'Internet Archive a renvoyé une capture existante du 27/03/2026.
- Les données de fabricants (COP catalogue, température limite de fonctionnement) ne sont pas utilisées comme référence : ce sont des sources à intérêt direct.
