# Écarts constatés pendant la collecte du test A (26/11/2026)

Ce fichier tient lieu du § 6 de `protocole.md`, laissé intact pour que son empreinte reste celle du gel (`648f3226…db881`, recalculée identique après la collecte dans `empreintes_sha256.txt`, avec les empreintes des données brutes). `plan_analyse.md` est lui aussi inchangé (`da698234…54f2`) ; son § 7 reste vide : aucun script d'analyse n'a été modifié, le calcul existant couvrait déjà les rapports de coût R / FC et R+ / FC et l'écart de durée R+ − FC.

| Écart | Détail | Traitement |
|:--|:--|:--|
| 2 erreurs API | HTTP 429 « web_search rate limit reached » : R, Large 4, `Sante_jeune_intermittent`, répétition 02 (tentative 2, après relance d'un tour incomplet) ; FC, GLM 5.3, `Science_voiture_electrique_CO2`, répétition 01 | Comptées dans le tableau descriptif, exclues des écarts entre bras (plan § 1) ; non relancées |
| 22 relances automatiques | 21 tours incomplets (arrêt après une recherche) et 1 texte vide, relancés une fois par le banc comme prévu | Seule la dernière tentative compte |
| 5 essais finaux incomplets | Large 4 : P1 × 3 (`Pression_fiscale_Belgique`, `Sante_rougeole` × 2), R (`Pression_fiscale_Belgique`), R+ (`Droit_treve_hivernale`) ; encore incomplets après relance | Gardés tels quels, comptés comme non aboutis |
| Durée | 267 min au lieu d'environ 3 h annoncées | Sans effet sur l'analyse |
| Coût | Estimation du banc après collecte : 6,71 $ de jetons + 3 523 recherches × 0,03 $ = 112,40 $ ; avec le facteur de facture 1,11 : 124,77 $, au-dessus de la fourchette annoncée (91,29 à 119,51 $). Les relances et les bras R et R+, qui recherchent plus que prévu, expliquent l'écart | Coût réel (console Mistral, relevé par Maxime) : 294,38 − 172,09 = **122,29 $**, soit 1,09 × l'estimation du banc |
