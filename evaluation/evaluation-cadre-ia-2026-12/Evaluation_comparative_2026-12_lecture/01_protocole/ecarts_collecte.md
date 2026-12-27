# Écarts au protocole : collecte du test de décembre

`protocole.md` est figé : son empreinte figure dans `empreintes_sha256.txt`. Les écarts sont donc consignés ici, et le protocole n'est pas modifié.

## 1. Relance des 8 essais en erreur API (04/12/2026)

- **Règle du protocole** (§ 4) : « erreur API conservée, l'essai n'est ni relancé ni remplacé ».
- **Décision** : Maxime Goelff, le 04/12/2026 vers 1 h 18 : « Relance d'abord les 8 questions ».
- **Constat** : la collecte s'est terminée le 04/12/2026 à 0 h 40 min 50 s, avec 208 essais aboutis sur 216. Les 8 essais manquants sont des erreurs du serveur, sans réponse du modèle :
  - **7 × HTTP 503**, « vLLM decode network error », sur GLM 5.3, question `Science_rendement_photovoltaique`. Ces 7 essais se sont suivis, de 0 h 11 min 19 s à 0 h 15 min 21 s. Ils concernent FC 02 et 03, FC+M 02 et 03, et FC+L 01 à 03. Il ne restait que 2 essais sur 9 dans cette case, et aucun pour FC+L.
  - **1 × HTTP 520** (Cloudflare) sur Large 4, question `Sante_jeune_intermittent`, FC 03, le 03/12/2026 à 22 h 47.
- **Relance** : lancée le 04/12/2026 à **1 h 19 min 14 s**, soit **38 min 24 s après la fin de la collecte**. C'est environ 1 h 04 après les erreurs 503 et 2 h 32 après l'erreur 520.
  - Annoncé avant le lancement : 8 essais, environ 2,00 $ (2,20 $ avec la correction de facture).
  - Le banc, les cadres (empreintes 289adb02…, 3bb6f100…, 4db1bf20…), les paramètres et la date transmise (3 décembre 2026) sont les mêmes que pour la collecte. Un essai à la fois.
  - Les 8 essais sont répartis en trois commandes successives, qui ne visent que les cases incomplètes. Le banc numérote après le dernier fichier `.txt` présent : les 8 nouveaux fichiers portent donc exactement les noms des essais manqués.
  - Les fichiers `_tentative1_erreur.json` et les lignes d'erreur du journal `_journal_api_mistral.csv` sont conservés. Sortie console : `relance_console.log`.
- **Différences avec la collecte initiale** :
  - la recherche web est faite le 4 décembre, 1 h à 2 h 30 plus tard que pour les essais remplacés ;
  - l'ordre des bras est tiré au hasard dans des plans de 4, 3 et 1 essais, et non dans le plan de 216.
- **Analyse** : le niveau 1 porte directement sur l'ensemble des essais aboutis, collecte et relance réunies, puisque Maxime ne voit pas d'obstacle à les analyser ensemble (04/12/2026). Cette base se justifie ainsi :
  - les textes envoyés au modèle sont identiques. Les JSON du banc donnent, pour chaque bras, la même empreinte du cadre et du prompt système complet, date comprise, dans la collecte et dans la relance. Le banc, les questions et les cadres ont aussi les empreintes du gel (`empreintes_sha256.txt`) ;
  - les erreurs sont des pannes du serveur : 7 erreurs 503 consécutives en 4 minutes, puis le service est rétabli. Elles ne tiennent pas au contenu des réponses, si bien que les relancer ne sélectionne pas de réponses ;
  - la collecte elle-même s'étale sur 6 h 25. Un décalage d'une à deux heures et demie dans l'état du web reste du même ordre.
  
  Les 208 essais initiaux restent identifiables par leur horodatage, si un contrôle est souhaité.

Commandes, lancées depuis `_outils`, l'une après l'autre (`CADRES` désigne les trois cadres de la commande du protocole, § 4) :

```
python -I -u lancer_tests_mistral_v3.py --racine ../Tests_serie_lecture_2026-12 --seulement Science_rendement_photovoltaique --modeles zai-glm-5-3 --bras fact-checking-ia,fact-checking-ia-marqueur --repetitions 2 --date 2026-12-03 --parallele 1 --cadres CADRES --oui
python -I -u lancer_tests_mistral_v3.py --racine ../Tests_serie_lecture_2026-12 --seulement Science_rendement_photovoltaique --modeles zai-glm-5-3 --bras fact-checking-ia-lecture --repetitions 3 --date 2026-12-03 --parallele 1 --cadres CADRES --oui
python -I -u lancer_tests_mistral_v3.py --racine ../Tests_serie_lecture_2026-12 --seulement Sante_jeune_intermittent --modeles mistral-large-4 --bras fact-checking-ia --repetitions 1 --date 2026-12-03 --parallele 1 --cadres CADRES --oui
```

**Résultat** : la relance s'est terminée le 04/12/2026 à 1 h 27 min 10 s.
- **7 essais aboutis sur 8**, tous ceux de GLM 5.3 sur le photovoltaïque, sans aucune erreur. Leurs textes comptent de 7 755 à 11 885 caractères.
- **L'essai Large 4 / `Sante_jeune_intermittent` / FC 03 a de nouveau échoué** : HTTP 520 (Cloudflare) après 40 s, à 1 h 26 min 29 s. La première erreur, le 03/12 à 22 h 47, était survenue après 192 s.
- **Coût de la relance** : 1,60 $, soit 0,22 $ de jetons et 46 recherches à 0,03 $. Coût total de la collecte, relance comprise : 77,05 $.
- **Empreintes** : les textes envoyés au modèle sont identiques dans les 215 essais aboutis, pour le cadre comme pour le prompt système complet, date comprise.
- **Incident de traçabilité** : la deuxième erreur a écrasé le fichier `Mistral_Large_4_API_Avec_cadre_fact-checking-ia_03_tentative1_erreur.json` de la première, parce que le nom du fichier est le même. Le journal `_journal_api_mistral.csv` garde les deux tentatives, avec leur heure, leur durée et le message d'erreur. Un JSON d'erreur ne contient que ces informations, il n'y avait pas de réponse du modèle : la perte se limite donc à ce doublon. Le banc n'a pas été modifié.
- **Bilan après cette relance** : 215 essais aboutis sur 216.

## 2. Dernière tentative pour l'essai Large 4 restant (04/12/2026)

- **Décision** : Maxime Goelff, après la relance : « Relance une fois en veillant à ne pas écraser le fichier d'erreur ». Il s'agit d'une seule tentative ; il n'y en aura pas d'autre, quel qu'en soit le résultat.
- **Protection du fichier d'erreur** : avant le lancement, le JSON d'erreur de 1 h 26 a été renommé `Mistral_Large_4_API_Avec_cadre_fact-checking-ia_03_tentative1_erreur_2026-12-04T0126.json`. Son empreinte SHA-256 est inchangée (cc8d2e0d…). Les scripts d'analyse ignorent les fichiers dont le nom contient `_tentative`.
- **Annonce** : 1 essai, environ 0,45 $.
- **Lancement** : le 04/12/2026 à 1 h 33 min 40 s, avec la même commande que la troisième commande du § 1. Sortie console : `relance2_console.log` (celle du § 1 est conservée).
- **Résultat** : **essai abouti** en 97 s, à 1 h 35 min 20 s. Il a fait 11 recherches et cite 18 liens, dont aucun mort et aucun hors résultats ; son texte compte 14 157 caractères. Coût : **0,35 $**.
- **Empreintes** : le cadre et le prompt système complet sont identiques à ceux des autres essais FC.

**Bilan final** : **216 essais aboutis sur 216**. Coût total de la collecte et des deux relances : **77,40 $**, soit 6,15 $ de jetons et 2 375 recherches à 0,03 $. Le journal de l'API garde les 9 lignes d'erreur et la réponse vide relancée automatiquement.
