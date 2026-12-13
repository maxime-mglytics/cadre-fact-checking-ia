# Errata de l'évaluation 2026-11 (établi le 26/11/2026)

Deux chiffres d'accroche de l'évaluation 2026-11 sont surestimés. Les données brutes et les scripts de 2026-11 sont justes ; ce sont deux mesures du banc v2 qui étaient biaisées. Les deux corrections réduisent l'avantage apparent du protocole sur les liens et sur le coût, dans des sens opposés : le gain sur les liens est plus faible qu'annoncé, et le surcoût aussi.

**Application (26/11/2026, sur décision de Maxime Goelff)** : les textes de remplacement du § 4 ont été appliqués au rapport (`Evaluation_comparative_2026-11/04_rapport/rapport.md`, avec un encadré d'errata), à la synthèse PDF (régénérée), au journal d'évaluation de 2026-11 et au journal de travail. Les versions d'origine sont conservées dans `Evaluation_comparative_2026-11/04_rapport/_avant_errata_2026-11-26/`. Les deux analyses du 25/11 restent en l'état (documents datés). Restent à corriger par Maxime : LinkedIn et le site.

## 1. Liens reconstruits : « divisés par 3 à 5 » devient « divisés par 2 à 3 »

**Cause.** Le banc v2 tient pour « vue par le modèle » toute URL présente dans les sorties de l'API, y compris dans les propres messages du modèle (texte et réflexion). Une URL inventée par le modèle et répétée par lui se trouve ainsi « vue ». La définition de `methode_niveau1.md` (2026-11) ne retient que les sorties d'outil (résultats de recherche et pages ouvertes). Recalcul avec cette définition stricte : `02_niveau1_indicateurs_automatiques/controle_liens_hors_resultats.py`.

| Bras | Banc v2 (publié) | Définition stricte | Réduction par rapport au placebo |
|:--|--:|--:|--:|
| Sans cadre | 4,5 % (1 lien sur 22) | 4,5 % | — |
| Placebo | 3,3 % | **4,4 %** | — |
| Fact-checking seul | 0,7 % | **1,5 %** | ÷ 2,9 (publié : ÷ 4,7) |
| Cadre complet | 1,0 % | **2,3 %** | ÷ 1,9 (publié : ÷ 3,3) |

**Confirmation indépendante.** Le test A (26/11/2026, 360 nouveaux essais, banc v3 avec la définition stricte) donne placebo 4,9 %, fact-checking 1,9 % : ÷ 2,6.

## 2. Coût : « 3 à 4 fois plus cher » devient « 1,6 à 2 fois plus cher »

**Cause.** L'estimation de coût du banc v2 ne compte que les jetons. Mistral facture aussi chaque appel de recherche web (30 $ pour 1 000 appels, ouverture de page comprise), qui représente plus de 90 % de la facture réelle : l'estimation avec recherches (155,27 $) est proche de la facture constatée en novembre (172,09 $). Recalcul : `02_niveau1_indicateurs_automatiques/controle_cout_complet_2026-11/` (`calcul_niveau1_v3.py --prix-recherche 0.03` sur les données de 2026-11).

| Bras | Coût publié (jetons) | Coût complet (jetons + recherches) | Rapport au placebo (IC 95 %) |
|:--|--:|--:|--:|
| Sans cadre | 0,006 $ | 0,144 $ | — |
| Placebo | 0,010 $ | 0,199 $ | — |
| Fact-checking seul | 0,029 $ | 0,309 $ | **× 1,59** [1,41 ; 1,81] (publié : × 2,9) |
| Cadre complet | 0,038 $ | 0,405 $ | **× 2,02** [1,78 ; 2,33] (publié : × 3,8) |

Le coût complet est une estimation du banc ; la facture réelle de novembre est environ 1,1 fois plus élevée, ce qui ne change pas les rapports.

## 3. Ce qui ne change pas

Réponses sourcées, sources par réponse, liens morts, pages ouvertes, recherches, durées et tout le niveau 2 (exactitude) restent tels que publiés.

## 4. Textes de remplacement proposés

| Emplacement | Texte publié | Texte proposé |
|:--|:--|:--|
| `04_rapport/rapport.md`, résumé, point 1 | « liens reconstruits 3 à 5 fois moins nombreux » | « liens reconstruits 2 à 3 fois moins nombreux » |
| idem | « Il coûte 3 à 4 fois plus et prend 2,3 à 3 fois plus de temps. » | « Il coûte 1,6 à 2 fois plus (recherches web comprises) et prend 2,3 à 3 fois plus de temps. » |
| `rapport.md`, tableau du § 1 | Colonnes « Liens hors résultats » (4,5 / 3,3 / 0,7 / 1,0 %) et « Coût / essai » (0,006 / 0,010 / 0,029 / 0,038 $) | 4,5 / 4,4 / 1,5 / 2,3 % et 0,144 / 0,199 / 0,309 / 0,405 $, avec une note renvoyant au présent errata |
| `rapport.md`, conclusion | « pour un coût 3 à 4 fois supérieur » | « pour un coût 1,6 à 2 fois supérieur » |
| Synthèse PDF, tuile liens | « ÷ 3 à 5 de liens reconstruits » | « ÷ 2 à 3 de liens reconstruits » |
| Synthèse PDF, tuile coût | « × 3 à 4 de coût par réponse » | « × 1,6 à 2 de coût par réponse » |
| Synthèse PDF, graphique « Et réduit les liens reconstruits » | 3,3 % / 0,7 % / 1,0 % | 4,4 % / 1,5 % / 2,3 % |
| Synthèse PDF, conclusion | « pour un coût trois à quatre fois supérieur » | « pour un coût 1,6 à 2 fois supérieur » |
| `Consignation_travaux_cadre_IA.md`, l. 341, 343, 371 | « 3 à 5 fois moins nombreux (−2,7 et −2,4 points) » ; « 3 à 4 fois plus chères » | « 2 à 3 fois moins nombreux (−2,9 et −2,1 points, définition stricte) » ; « 1,6 à 2 fois plus chères (recherches web comprises) » |
| LinkedIn, site mglytics.be | Selon ce qui a été publié | Mêmes formulations ; mentionner la correction plutôt que remplacer en silence |

Formulation d'ensemble proposée, en remplacement de celle de l'analyse du 25/11 : « Par rapport à une simple consigne de vérification, 2 à 3 fois moins de liens reconstruits et davantage de pages réellement lues, sans gain mesurable sur les erreurs, pour un coût 1,6 à 2 fois plus élevé. »

Les deux analyses du 25/11 (`Analyse_cadre_methodologique_IA_par_Claude-Opus-5.5_2026-11-25.md` et `…_par_Mistral-Large-4_…`) reprennent les chiffres publiés ; ce sont des documents datés, à laisser en l'état avec un renvoi au présent errata si besoin.
