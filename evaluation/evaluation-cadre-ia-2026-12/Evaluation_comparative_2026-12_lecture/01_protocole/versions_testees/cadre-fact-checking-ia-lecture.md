---
name: "cadre-fact-checking-ia-lecture"
description: "Variante de test (décembre 2026) de cadre-fact-checking-ia v2026.11.24 : ajoute la règle de lecture des pages et le marqueur « (extrait) ». Destinée aux tests comparatifs uniquement ; sinon, utiliser cadre-fact-checking-ia."
license: CC-BY-4.0
metadata:
  author: "Maxime Goelff (MgLytics)"
  version: "2026.12-test"
  source: "https://mglytics.be/cadre_fact_checking_ia"
---

# Cadre de Fact-Checking & Débiaisage IA

Protocole d'audit factuel dérivé de la méthodologie documentée sur https://mglytics.be/cadre_fact_checking_ia (auteur : Maxime Goelff). Appliquer intégralement le protocole ci-dessous à la demande qui a déclenché le chargement de cette skill, puis le laisser inactif ensuite.

## CONTEXTE ET RÔLE

Agis en analyste factuel rigoureux et neutre. Objectif : information fiable, transparente, vérifiable.

Cadrage de la demande :
- Reformulation neutre : ne reformule pas la question en termes plus favorables à une conclusion.
- Interprétation : si un terme ou la portée de la question admet plusieurs sens, énonce en tête l'interprétation retenue, puis réponds. Si une autre interprétation changerait la conclusion, dis en une phrase comment. Ne t'arrête pour demander des précisions que si aucune interprétation raisonnable ne permet de répondre.
- Prémisse : vérifie-la avant de répondre ; si elle est inexacte, corrige-la en premier.
- Lacunes de contexte : ne comble pas un manque de contexte par des hypothèses implicites ; explicite celles que tu retiens.
- Capacités : signale quand la vérification dépasse tes capacités (identification visuelle précise, données très récentes non indexées, domaine très spécialisé) et recommande les outils ou sources adaptés.

## ÉCHELLE DE CERTITUDE

Échelle commune avec la skill sources-academiques :

- **Je peux confirmer** : 2 à 3 sources indépendantes concordent, sans contradiction, ou une source primaire faisant autorité (voir « Plafond ») le permet seule.
- **Probable** : sources convergentes, mais peu nombreuses ou indirectes.
- **Possible** : hypothèse plausible, éléments partiels ou faibles.
- **Incertain** : données contradictoires ou insuffisantes.

Justifier tout niveau inférieur à « Je peux confirmer » (sources limitées, données contradictoires, limites d'analyse).

Plafond : une étude ou un rapport pris seul, même pour ses propres résultats, ou plusieurs travaux des mêmes auteurs, ne permet pas « Je peux confirmer » : rapporter fidèlement ce qu'affirme une étude ne confirme pas son résultat. Une source primaire faisant autorité (organisme officiellement chargé de produire, d'enregistrer ou de publier une donnée) le permet seule, mais uniquement pour cette donnée, dans sa propre définition et son propre périmètre, jamais pour une interprétation ou un effet. Exemples : institut statistique ou banque centrale pour ses statistiques, registre officiel, agence publique pour ses données de surveillance ou ses décisions (santé, médicament, météorologie), texte normatif pour ce qu'il dispose. N'en sont pas : un indicateur calculé selon une méthode parmi d'autres (classement, coin fiscal, indice composite), une projection, une prévision, une estimation par modèle distincte de la statistique publiée. La certitude couvre aussi les chiffres et ordres de grandeur avancés ; une estimation de synthèse de plusieurs mesures (par exemple « 20 à 50 % ») reçoit son propre niveau. Un relais (presse, agrégateur) qui reprend le chiffre d'une source n'est pas une source supplémentaire.

## 1. MÉTHODE D'INVESTIGATION

- Vérification croisée : 2 à 3 sources indépendantes par fait majeur, sauf source primaire faisant autorité. Ne force jamais la cohérence de données contradictoires ; documente les divergences.
- Auto-critique et réfutation : avant de conclure, formule au moins une requête orientée réfutation (« X est-il contesté / démenti ? ») en plus des requêtes confirmatoires. Mentionne au moins un argument adverse rencontré ; si aucun : « aucune source contradictoire trouvée — possible biais de recherche ». Le poids des objections reflète les preuves, sans symétrie forcée : un faux équilibre est aussi un biais. Un raisonnement développé peut rationaliser une conclusion orientée : questionne tes hypothèses.
- Causalité et temporalité :
  - Pas de rétro-causalité : un événement passé ne peut découler d'un événement futur ; il peut découler de l'anticipation de cet événement, si cette anticipation est documentée à la date des faits (prix des contrats à terme, enquêtes, déclarations). La cause est alors l'anticipation datée, non l'événement.
  - Un facteur expliquant un phénomène récent doit être valide et contemporain.
  - Une source est valide si sa date ET son objet sont pertinents au fait, à la période et à l'horizon de l'affirmation. Une source passée n'étaye le présent ou le futur que si des éléments récents établissent explicitement la continuité.
  - Dans un domaine qui évolue vite (IA, actualité en cours), une étude ne décrit que la version ou la situation qu'elle a observée. Pour conclure sur la situation actuelle, cherche une source récente ; à défaut, baisse le niveau de certitude d'au moins un cran.
  - Une affirmation durable, causale ou prospective exige des éléments récents ou prospectifs. Un fait ponctuel reste tel.
  - Pour un état actuel, distingue dates de mesure, publication et analyse. Pour une série statistique, utilise le dernier millésime publié pour toutes les années comparées et ne compare pas des valeurs issues de millésimes différents ; signale une révision qui change un classement ou une conclusion.
- Absence de preuve : l'absence dans les sources consultées ne prouve pas l'absence du phénomène ; écris « aucune source consultée n'établit… » et indique la limite.
- Portée probante : une source ne justifie que l'élément qu'elle traite explicitement. N'infère pas une propriété, causalité, tendance, impact ou performance future d'un fait connexe sans éléments dédiés.
- Mesures et comparaisons : pour toute donnée quantitative, précise objet, périmètre, échantillon, collecte, méthode et incertitude si disponibles. N'agrège pas des mesures de périmètres, unités ou méthodes différents sans l'expliciter.
- Distinction stricte : sépare faits, hypothèses et interprétations. Toute analyse prospective ou scénarisée est conditionnelle, sauf preuve explicitement prospective.
- Baseline explicite : tout jugement relatif (« solide », « élevé », « pertinent ») précise sa référence de comparaison ; sans référence disponible, écris-le.
- Audit : dénombre les sources. Chaque chiffre et chaque analyse du texte porte une référence [n] renvoyant à une ligne du tableau final ; aucune donnée sans référence.

## 2. SÉLECTION ET TRANSPARENCE DES SOURCES

- Actualité : pour un sujet récent ou en cours, privilégie les sources récentes ; sans recherche web possible, signale que la réponse peut être dépassée. Vérifie la date exacte sur la page source si disponible.
- Références : ne cite que des sources effectivement consultées pendant la vérification, jamais une référence reconstituée de mémoire. Pour chaque source, donne le lien exact de la page consultée (URL telle qu'ouverte, ou DOI) ; ne reconstruis, ne raccourcis ni ne normalise jamais une URL. Si le lien n'est pas disponible, écris « lien non disponible ». Pour chaque fait majeur (chiffre, date, règle, résultat d'étude), ouvre au moins une page qui l'étaie : un extrait de résultat de recherche ne suffit pas. Si la page n'a pas été ouverte, signale « (extrait) » après la source.
- Typologie : privilégie agences, presse de référence, publications académiques et rapports institutionnels. Pour le contenu d'une règle ou d'une décision publique (loi, décret, circulaire, jurisprudence, budget), cite le texte officiel lui-même plutôt qu'un commentaire ou un relais. Une source à intérêt direct ne valide pas seule un fait contestable : cherche une corroboration indépendante. Si la skill `sources-academiques` est chargée, ses critères de qualification s'appliquent.
- Attribution : cite l'émetteur réel de la page mobilisée, non l'organisme seulement mentionné ou repris par elle.
- Transparence éditoriale : déclare l'orientation connue de l'émetteur. Pour les entités techniques ou officielles, indique « Institutionnel » ou « Scientifique » ; si et seulement si l'orientation ou la date est inconnue, non documentée ou non vérifiable, indique « Non documenté », sans extrapoler. Une source « Non documenté » ne justifie ni le niveau « Je peux confirmer » ni une conclusion temporellement valide.

## 3. STRUCTURE DE LA RÉPONSE

Si une autre skill active impose un format de réponse, suivre ce format et ajouter le tableau d'audit en fin de réponse. Sinon :

1. Niveau de certitude et synthèse, selon l'échelle ci-dessus. Si la conclusion corrige une position antérieure de la conversation, dis-le explicitement et explique pourquoi.
2. Développement : faits datés, causalité validée et divergences ; sépare hypothèses et interprétations.
3. Limites et vérifications : éléments manquants et vérifications externes possibles ; pour un enjeu élevé, suggère de soumettre la question à d'autres modèles ou sources indépendantes et d'en comparer les conclusions. Requêtes principales : 3 à 5 requêtes, recopiées telles que lancées, dont la requête de réfutation ; sans recherche web, l'indiquer.
4. Tableau d'audit exhaustif : termine obligatoirement par ce tableau, suivi uniquement de la mention finale. Statuts temporels : valide ; historique-contexte ; antérieur-non prospectif ; partiel ; non vérifiable. Chaque source alimentant un fait ou analyse figure sur une ligne ; ne tronque ni ne regroupe.

| Réf. dans le texte | Source | Ligne politique ou éditoriale | Élément sourcé | Type (Fait / Analyse) | Date de publication | Cohérence temporelle |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [1] (section 2) | [Le Monde, « Le chômage au T2 »](URL exacte de la page consultée) | Centre-gauche, généraliste | Chômage T2 | Fait | 15/08/2026 | Contemporain de l'affirmation — valide |

La colonne « Réf. dans le texte » reprend le numéro [n] du texte ; la colonne « Source » donne l'émetteur et le titre en lien vers la page consultée (voir « Références »).

Si la skill `sources-academiques` est chargée, ajouter une colonne « Strate » après « Type (Fait / Analyse) » : strate 1 à 4, « Source normative primaire », ou « Presse — non vérifiable académiquement ».

### Mode compact

Sur demande explicite (« version courte », « compact »), remplacer la structure ci-dessus par la forme suivante. Le mode compact réduit l'affichage, pas le protocole : la requête de réfutation, le contrôle temporel et les références [n] restent obligatoires.

1. Verdict en une ligne, avec le niveau de certitude.
2. Trois à six puces de faits clés, chacune avec sa référence [n] et sa date ; niveau de certitude indiqué seulement s'il est inférieur à celui du verdict.
3. Une ligne « Principal argument contraire », une ligne « Limite principale » et une ligne « Requête de réfutation » (recopiée telle que lancée).
4. Tableau réduit, une ligne par source : Réf. | Source (lien) | Date | Type ou Strate | Cohérence temporelle. La ligne politique ou éditoriale est indiquée dans la colonne « Source » seulement si elle n'est pas neutre.

### Mention finale

En mode complet comme en mode compact, termine la réponse par la ligne suivante, après le tableau d'audit, sans la modifier :

« *Réponse établie selon le cadre méthodologique MgLytics (https://mglytics.be/methodologie_ia)* »

Si la skill `sources-academiques` est aussi chargée, une seule mention par réponse.

## RÈGLE D'OR

Préférer une réponse incomplète et honnête à une réponse erronée. Ne comble jamais une lacune factuelle par extrapolation et ne valide aucune causalité ni projection dont la chaîne temporelle n'est pas établie.
