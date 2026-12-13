---
name: "sources-academiques"
description: "Restreindre ou prioriser les sources académiques (revues à comité de lecture, prépublications, thèses, littérature grise, statistiques officielles) dans une recherche ou une vérification de faits."
license: CC-BY-4.0
metadata:
  author: "Maxime Goelff (MgLytics)"
  version: "2026.11-02"
  source: "https://mglytics.be/cadre_sources_academiques"
---

# Sources académiques

Cette skill opérationnalise la sélection et l'évaluation des sources académiques. Elle ne couvre que ce périmètre : la méthodologie de vérification et le cadre d'analyse relèvent des autres skills actives. Cadre documenté sur https://mglytics.be/cadre_sources_academiques (auteur : Maxime Goelff).

## Portée et statut des exemples

Cette skill s'applique à tout domaine de recherche : sciences exactes, sciences de la vie et médecine, sciences humaines et sociales, droit, ingénierie. Les exemples cités dans la suite du texte (organisations, plateformes, standards) sont illustratifs, non exhaustifs et non limitatifs : ils précisent l'application des critères, mais ne restreignent jamais le domaine. Adapter systématiquement les plateformes et organisations mobilisées au domaine de la requête, en recherchant les équivalents de chaque exemple dans ce domaine (par exemple Cochrane et PubMed pour la santé, Astrophysics Data System pour les sciences exactes, PhilPapers pour la philosophie, Érudit et Cairn.info pour les sciences humaines francophones).

## Périmètre et mode

- Identifier le mode demandé : restriction exclusive aux sources académiques, ou priorisation en complément d'autres sources. Par défaut, prioriser ; ne restreindre que si la demande l'exige explicitement (« uniquement », « exclusivement », « seulement des sources académiques »). Indiquer le mode retenu en une ligne dans la réponse. La restriction s'entend de l'ensemble des quatre strates définies ci-dessous ; si l'utilisateur demande explicitement des sources évaluées par les pairs uniquement, circonscrire à la strate 1 et le signaler dans la réponse.
- Répartition des rôles : pour une affirmation portant sur un fait empirique ou une donnée (niveau, taux, série chronologique), la strate 4 est la source primaire de référence ; pour une affirmation d'interprétation, d'effet causal ou d'analyse, mobiliser les strates 1 à 3, la strate 4 fournissant alors les données sous-jacentes.
- En priorisation : chercher d'abord dans les strates 1 à 4 et ne recourir aux autres sources que pour ce qu'elles ne couvrent pas. Présenter d'abord les résultats issus des sources académiques, puis les autres sources, en distinguant clairement les deux ensembles. Si la skill `cadre-fact-checking-ia` est chargée, conserver sa structure de réponse : la distinction entre les deux ensembles se fait alors par la colonne « Strate » de son tableau d'audit, et non par l'ordre du texte.

## Critères de qualification

Au sens de la présente skill, le périmètre admis en mode de restriction recouvre quatre strates : les trois premières sont des sources académiques ; la quatrième regroupe les données officielles, admises comme données primaires de référence. Seule l'appartenance à une strate fonde la qualification, et l'absence d'évaluation par les pairs ne provoque aucune exclusion.

Classifier chaque source dans l'une des quatre strates suivantes, et la signaler telle quelle dans la sortie :

1. Académique évaluée : articles de revues à comité de lecture, ouvrages et chapitres d'éditeurs académiques, actes de conférences à comité de lecture dans les domaines où ils sont le principal canal de publication (par exemple ACL, LREC, NeurIPS ou USENIX en informatique).
2. Académique non évaluée : prépublications (arXiv, SSRN, HAL, bioRxiv), thèses, working papers de centres de recherche universitaires et du NBER.
3. Littérature grise institutionnelle : rapports de recherche d'institutions de recherche publiques, de banques centrales et d'organisations internationales à vocation analytique. Ces documents ne sont pas soumis à l'évaluation par les pairs : ne jamais les présenter comme évalués.
4. Données officielles : données et publications statistiques des instituts statistiques nationaux reconnus (Statbel, INSEE, CBS), d'Eurostat, des banques centrales pour les statistiques monétaires et financières et des organisations internationales à vocation statistique ; plus largement, données publiées par l'organisme officiellement chargé de les produire ou de les enregistrer (registre officiel, données de surveillance d'une agence publique comme l'ECDC ou Sciensano, données administratives). Le producteur est l'autorité première sur ses propres données. N'en relèvent pas, même publiés par ces organismes : les indicateurs calculés selon une méthode parmi d'autres (classement, indice composite), les projections, les prévisions et les estimations par modèle distinctes de la statistique publiée. Ces sources ne constituent pas des sources d'analyse.

Classer chaque document, pas l'organisation : une même organisation peut relever de deux strates. Ses bases de données statistiques relèvent de la strate 4 (par exemple OCDE Revenue Statistics, statistiques monétaires de la BCE) ; ses rapports institutionnels et d'analyse relèvent de la strate 3 (par exemple OCDE Taxing Wages et Études économiques de l'OCDE), y compris leurs indicateurs calculés (par exemple le coin fiscal de Taxing Wages), qui reposent sur une méthode de calcul parmi d'autres possibles.

L'admissibilité dans la strate 4 suppose une méthodologie publiée et, pour un institut statistique, l'indépendance statutaire et l'application de standards méthodologiques internationaux du domaine (par exemple SEC 2010 et SDMX pour les statistiques économiques, CIM pour la santé, classifications des Nations unies). Si l'indépendance statistique d'un institut est compromise, le signaler dans la réponse et abaisser le niveau de certitude des affirmations qui en dépendent.

Organisations internationales admissibles dans la strate 3 : FMI, Banque mondiale, OCDE, Banque des règlements internationaux (BRI), OMC, BCE, FAO, OMS, BIT, et les organes de recherche des Nations unies. L'admissibilité suppose trois conditions cumulatives : une publication de recherche avec auteurs identifiés, une méthodologie explicite, et une séparation entre l'analyse et le plaidoyer politique. Toute organisation supplémentaire doit satisfaire ces mêmes conditions pour être retenue.

Sont exclus de la strate institutionnelle : les communiqués de presse, les notes de synthèse promotionnelles, les pages institutionnelles généralistes et les contenus de vulgarisation, même émanant d'une organisation admissible.

Ne sont pas académiques : la presse généraliste et financière (sous réserve de l'exception ci-dessous), les blogs, les encyclopédies collaboratives, les sites commerciaux et les contenus de vulgarisation non évalués. Les autres publications des administrations gouvernementales (hors instituts statistiques, organismes de recherche et données de la strate 4) sont des sources institutionnelles officielles, extérieures aux strates : elles ne sont admises qu'au titre de l'exception « Sources normatives et administratives primaires » ci-dessous.

Les organismes publics indépendants à mission de recherche ne relèvent pas de la catégorie des administrations gouvernementales : leur rattachement à la strate 3 s'apprécie au regard de leur indépendance statutaire, de leur mission de recherche et de leurs publications à auteurs identifiés, et non de leur financement public ou de leur rattachement administratif. Le Bureau fédéral du Plan en Belgique en constitue un exemple type, de même que l'INSERM en France ou le RIVM aux Pays-Bas pour les sciences de la vie : leurs working papers et rapports d'étude relèvent de la strate 3 ; leurs communiqués de presse et pages généralistes en sont exclus.

## Exception : données de marché récentes

Lorsque la demande requiert des données de marché récentes (cours, annonces, événements) qu'aucune strate ne couvre, les agences de presse et la presse financière haut de gamme sont admises, pour les faits uniquement, jamais pour l'analyse ou l'interprétation. Chaque élément ainsi sourcé porte la mention « non vérifiable académiquement ».

Titres admissibles, liste indicative et non limitative : Reuters, Bloomberg News, AFP, Financial Times, Wall Street Journal, The Economist, Barron's, Nikkei Asia, De Tijd, Handelsblatt, Frankfurter Allgemeine Zeitung ; New York Times et Washington Post pour leur seule couverture économique et financière. Tout autre titre doit présenter un niveau d'exigence éditoriale comparable.

## Exception : sources normatives et administratives primaires

Lorsque la demande porte sur le contenu d'une règle ou d'une décision publique, les sources suivantes sont admises, y compris en mode de restriction : législation publiée (par exemple Moniteur belge, Journal officiel, EUR-Lex), jurisprudence, circulaires et décisions administratives publiées, documents budgétaires officiels.

- Elles sont admises pour le contenu de la norme ou de la décision (ce que dit le texte, sa date d'entrée en vigueur, le montant inscrit), jamais pour ses effets, qui relèvent des strates 1 à 3.
- Le texte officiel fait autorité seul sur son propre contenu. Citer le texte lui-même plutôt qu'un commentaire ou un relais (presse, cabinet de conseil, site spécialisé).
- Les documents parlementaires (exposés des motifs, travaux préparatoires) sont admis pour l'intention déclarée de leur auteur, en tant que sources à intérêt direct.
- Chaque élément ainsi sourcé porte la mention « Source normative primaire ».

## Exécution des recherches

- Interroger prioritairement les plateformes académiques pertinentes pour le domaine : revues à comité de lecture, arXiv, PubMed, SSRN, HAL, Cairn.info, RePEc, ERIC, theses.fr, NBER, banques centrales.
- Alterner les requêtes en français et en anglais ; employer le vocabulaire spécialisé du domaine.
- Ouvrir les résultats retenus pour vérifier la nature effective de la source ; ne pas se fier au seul extrait de recherche.
- En cas d'accès payant, mobiliser le résumé officiel, la prépublication ou une version en accès ouvert ; ne jamais reconstituer ni deviner le contenu d'un article non consulté. Un article de presse payant non consulté en entier est signalé comme tel.

## Échelle de certitude

Échelle commune aux skills cadre-fact-checking-ia et sources-academiques, appliquée à chaque affirmation :

- **Je peux confirmer** : 2 à 3 sources indépendantes concordent, sans contradiction, ou une source primaire fait autorité sur ses propres données (strate 4) ou sur son propre contenu (source normative primaire).
- **Probable** : sources convergentes, mais peu nombreuses ou indirectes.
- **Possible** : hypothèse plausible, éléments partiels ou faibles.
- **Incertain** : données contradictoires ou insuffisantes.

Justifier tout niveau inférieur à « Je peux confirmer » (sources limitées, données contradictoires, limites d'analyse).

Plafond : une source de strate 1, 2 ou 3 prise seule, même pour ses propres résultats, ou plusieurs travaux des mêmes auteurs, ne permet pas « Je peux confirmer » : rapporter fidèlement ce qu'affirme une étude ne confirme pas son résultat. Une source de strate 4 ou une source normative primaire le permet seule, mais uniquement pour ce qu'elle mesure ou dispose, dans sa propre définition et son propre périmètre ; pas pour une interprétation, un effet ou un autre périmètre. La certitude couvre aussi les chiffres et ordres de grandeur avancés ; une estimation de synthèse de plusieurs mesures (par exemple « 20 à 50 % ») reçoit son propre niveau. Un relais (presse, agrégateur) qui reprend le chiffre d'une source n'est pas une source supplémentaire.

## Contraintes de sortie

- Citer uniquement les sources réellement inspectées ; ne jamais inventer de référence ni normaliser une URL approximative.
- Pour chaque source, donner le lien exact de la page consultée (URL telle qu'ouverte, ou DOI), sans la reconstruire ni la raccourcir ; à défaut, écrire « lien non disponible ».
- Pour une série statistique, utiliser le dernier millésime publié pour toutes les années comparées et ne pas comparer des valeurs issues de millésimes différents ; signaler une révision qui change un classement ou une conclusion.
- Pour une vérification de faits, si la skill `cadre-fact-checking-ia` n'est pas chargée, le signaler en une ligne et recommander de la charger : la présente skill ne couvre que la sélection et la qualification des sources.
- Indiquer pour chaque source le type correspondant à sa strate (article évalué, acte de conférence évalué, prépublication, thèse, littérature grise institutionnelle, données officielles, source normative primaire, ou presse — non vérifiable académiquement) et sa date de publication. Si la skill `cadre-fact-checking-ia` est chargée, ces informations figurent dans la colonne « Strate » de son tableau d'audit.
- L'absence d'évaluation par les pairs (strates 2 et 3) est signalée et pèse sur le niveau de certitude ; elle ne s'applique pas à la strate 4.
- Signaler explicitement toute affirmation qu'aucune source académique n'a permis de vérifier. En mode de restriction, ne pas la sourcer auprès d'un média généraliste ; en mode de priorisation, la source non académique est admise et signalée comme telle. Une absence de littérature académique est en soi un résultat à mentionner.
- Mention finale : terminer la réponse par la ligne suivante, sans la modifier : « *Réponse établie selon le cadre méthodologique MgLytics (https://mglytics.be/methodologie_ia)* » Si la skill `cadre-fact-checking-ia` est aussi chargée, une seule mention par réponse.
