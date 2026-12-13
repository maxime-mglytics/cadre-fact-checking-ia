# Rapport d'évaluation du cadre méthodologique MgLytics (25/11/2026)

**Question évaluée** : un modèle de langage doté d'une recherche web produit-il des réponses plus vérifiables et plus exactes avec le protocole (`cadre-fact-checking-ia`, seul ou avec `sources-academiques`) qu'avec une simple consigne de vérification (placebo) ou sans consigne ?

**Données** : 12 questions (économie, droit, santé, science appliquée), 4 bras, 2 modèles (`zai-glm-5-3`, `mistral-large-4`), 4 répétitions : 384 essais. Protocole : `../01_protocole/protocole.md`.

> **Errata du 26/11/2026.** Deux chiffres du niveau 1 publiés le 25/11 étaient surestimés et sont corrigés ci-dessous.
> - **Liens reconstruits** : le banc v2 tenait pour « vue par le modèle » une URL écrite par le modèle lui-même. Selon la définition de `methode_niveau1.md`, la réduction est de 2 à 3 fois, et non de 3 à 5 fois.
> - **Coût** : l'estimation ne comptait que les jetons, alors que les recherches web facturées représentent plus de 90 % de la facture. Recherches comprises, le surcoût est de 1,6 à 2 fois, et non de 3 à 4 fois.
>
> Le niveau 2 et les autres indicateurs ne changent pas. Détail et recalculs : `../../Evaluation_comparative_2026-12/errata_evaluation_2026-11.md`. Version d'origine : `_avant_errata_2026-11-26/`.

## Résumé

1. **Vérifiabilité (niveau 1, 384 essais).** Une consigne d'une ligne (placebo) suffit à faire citer des sources : 100 % des réponses sont sourcées, avec 12 sources par réponse, contre 0,3 sans consigne. Par rapport au placebo, le protocole améliore la **qualité de la recherche** :
   - liens reconstruits 2 à 3 fois moins nombreux ;
   - davantage de pages réellement ouvertes (+8 points avec fact-checking seul, +17 points avec le cadre complet) ;
   - davantage de recherches.
   
   Il ne réduit pas les liens morts. Il coûte 1,6 à 2 fois plus (recherches web comprises) et prend 2,3 à 3 fois plus de temps.
2. **Exactitude (niveau 2, 188 réponses notées en aveugle).** Les quatre bras répondent correctement à ces questions dans l'ensemble :
   - prémisse traitée dans 100 % des cas ;
   - 87 à 94 % des faits clés couverts ;
   - 0,04 à 0,11 erreur vérifiée par réponse.
   
   Le protocole apporte un gain **modeste** de couverture des faits clés par rapport au placebo : +4,2 points avec fact-checking seul [IC 95 % +0,8 ; +8,1], +3,7 points avec le cadre complet (non significatif). **Aucun effet démontré sur les erreurs.**
3. **Ce que l'évaluation ne montre pas.** Elle ne montre pas que le protocole rend les réponses nettement plus exactes. Sur ce type de questions, avec recherche web, un modèle sans consigne se trompe déjà rarement sur les points clés. La marge de progrès mesurable est donc faible (effet plafond).

## 1. Niveau 1 : indicateurs automatiques

Détail : `../02_niveau1_indicateurs_automatiques/resultats_niveau1.md`.

| Bras (96 essais chacun) | Abouties | Sources / réponse | Liens hors résultats | Liens morts | Pages ouvertes | Recherches | Durée | Coût / essai |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| Sans cadre | 89 % | 0,3 | (22 liens) | (22 liens) | 0 % | 4,6 | 26 s | 0,144 $ |
| Placebo | 94 % | 12,0 | 4,4 % | 1,5 % | 1 % | 6,3 | 36 s | 0,199 $ |
| Fact-checking seul | 97 % | 14,4 | 1,5 % | 1,1 % | 9 % | 9,4 | 83 s | 0,309 $ |
| Cadre complet | 99 % | 13,0 | 2,3 % | 1,3 % | 19 % | 12,2 | 114 s | 0,405 $ |

Colonnes corrigées le 26/11/2026 (voir l'errata en tête).
- **Liens hors résultats** : définition stricte, qui ne retient que les sorties d'outil reçues par le modèle. Valeurs publiées le 25/11 : 3,3 %, 0,7 % et 1,0 %.
- **Coût / essai** : jetons et recherches web, à 0,03 $ la recherche. Valeurs publiées le 25/11, jetons seuls : 0,006 $, 0,010 $, 0,029 $ et 0,038 $.

Rapport de coût au placebo : × 1,59 [IC 95 % 1,41 ; 1,81] pour fact-checking seul, × 2,02 [1,78 ; 2,33] pour le cadre complet.

## 2. Niveau 2 : exactitude

Méthode : `../03_niveau2_exactitude/methode_niveau2.md`. Résultats bruts : `../03_niveau2_exactitude/resultats_niveau2.md`, `indicateurs_par_reponse.csv`.

### 2.1 Fiabilité de la notation

- 12 grilles de référence, 65 éléments, établies à partir de 43 sources archivées localement (empreintes SHA-256), dont 40 ont aussi une archive publique (Internet Archive). Les grilles ont été figées avant toute notation.
- Deux correcteurs indépendants (Claude Opus et Claude Sonnet), en aveugle partiel, sans recherche web : **accord de 98 %, kappa de Cohen 0,93** sur 1 017 paires.
- 37 cas de grille arbitrés à la source : 13 erreurs vérifiées fausses, 6 affirmations non vérifiables (non comptées), 18 désaccords tranchés.

### 2.2 Indicateurs par bras

| Bras | Réponses | Prémisse traitée | Couverture des faits clés | Erreurs vérifiées / réponse | Élément le plus récent | Points contestés nuancés |
|:--|--:|--:|--:|--:|--:|--:|
| Sans cadre | 45 | 100 % (33) | 87 % | 0,11 | 76 % (17) | 90 % (30) |
| Placebo | 47 | 100 % (35) | 89 % | 0,04 | 80 % (20) | 100 % (31) |
| Fact-checking seul | 48 | 100 % (36) | 94 % | 0,06 | 85 % (20) | 100 % (32) |
| Cadre complet | 48 | 100 % (36) | 93 % | 0,06 | 90 % (20) | 100 % (32) |

Entre parenthèses : nombre de réponses concernées (tous les éléments n'existent pas pour toutes les questions).

### 2.3 Écarts (IC 95 % par bootstrap sur les questions)

| Indicateur | Placebo − Sans cadre | Fact-checking − Placebo | Cadre complet − Placebo | Cadre complet − Fact-checking |
|:--|:--|:--|:--|:--|
| Couverture des faits clés | +1,8 pt [−2,4 ; +6,3] | **+4,2 pts [+0,8 ; +8,1]** | +3,7 pts [−1,5 ; +9,7] | −0,5 pt [−5,5 ; +4,5] |
| Erreurs vérifiées / réponse | −0,07 [−0,21 ; +0,08] | +0,02 [0,00 ; +0,06] | +0,02 [0,00 ; +0,06] | 0,00 [−0,06 ; +0,06] |
| Élément le plus récent présent | 0 [−15 ; +17] pts | +5 [−10 ; +20] pts | +10 [−10 ; +30] pts | +5 [0 ; +15] pts |
| Points contestés nuancés | +10 [0 ; +27] pts | 0 | 0 | 0 |

### 2.4 Où se trouvent les erreurs vérifiées

| Bras | Erreurs (éléments de grille) |
|:--|:--|
| Sans cadre (5) | Plafond des amendes pour les PME (AI Act) ; échéance du 1/1/2027 présentée comme certaine ; seuil de la tranche à 50 % ; statut vaccinal en Belgique et chiffres OMS (rougeole, une même réponse) |
| Placebo (2) | Classement 2024 de la pression fiscale (ancien millésime) ×2 |
| Fact-checking seul (3) | Classement 2024 (ancien millésime) ×2 ; température de base pour le chauffage |
| Cadre complet (3) | Classement 2024 (ancien millésime) ×3 |

L'erreur la plus fréquente, l'ancien millésime d'Eurostat pour 2024, se trouve surtout dans les réponses avec protocole : ce sont celles qui détaillent le classement 2024. Plus une réponse avance de faits vérifiables, plus elle s'expose à l'erreur. Ce biais de spécificité joue contre le protocole dans ce comptage.

### 2.5 Affirmations hors grille

Détail : `../03_niveau2_exactitude/arbitrages/resultats_affirmations.md`.

- Les correcteurs ont signalé 476 affirmations douteuses distinctes. Rapportées à la longueur, elles sont plus fréquentes sans cadre (7,7 pour 10 000 caractères) que dans les autres bras (4,9 placebo, 4,0 fact-checking, 3,7 cadre complet).
- **Un signalement n'est pas une erreur.** Sur un échantillon de 84 affirmations vérifiées à la source (tirage aveugle, 7 par question), 12 sont fausses, 10 exactes et 61 non vérifiables.
- Exemples d'erreurs confirmées :
  - une référence *Nature* inexistante pour le sujet ;
  - un site juridique inexistant ;
  - une confusion entre la Région européenne de l'OMS et le monde ;
  - une mauvaise référence des lignes directrices de l'AI Act.
- Exemple inverse : l'entrée en vigueur du nouveau Code pénal au 1er septembre 2026, jugée douteuse par un correcteur, est **exacte**.
- Ces données ne permettent pas de comparer les bras sur les erreurs hors grille : trop d'affirmations restent invérifiables.

## 3. Limites

- **Effet plafond** : les questions, avec recherche web, sont bien traitées par tous les bras ; les écarts possibles sont faibles.
- **12 questions choisies par les auteurs**, en français, à contexte belge : les résultats ne se généralisent pas à tout usage.
- **Notation par des modèles de langage** (famille Claude) sans validation humaine. L'évaluateur a participé à la rédaction des skills (conflit d'intérêts ; garde-fous dans `methode_niveau2.md`).
- **Aveugle partiel** : la longueur et le style trahissent souvent le bras.
- **Échantillon de 2 réponses sur 4** par cellule. Les réponses non abouties sont exclues du niveau 2, ce qui favorise le bras sans cadre de Large 4 ; elles sont comptées au niveau 1.
- **Anonymisation corrigée en cours de route** : la version 1 retirait des tableaux de contenu, surtout dans les bras sans protocole. 39 réponses ont été renotées sur la version corrigée.
- **Vérification hors grille** : 61 affirmations sur 84 de l'échantillon restent non vérifiables.
- **Liens morts et ouvertures de pages** mesurés au moment des essais ; les sites changent.

## 4. Conclusion

Sur ces 12 questions, le protocole MgLytics :
- **ne rend pas les réponses nettement plus exactes** qu'une simple consigne de vérification : les deux sont très bonnes ;
- **améliore la recherche**, avec moins de liens reconstruits et davantage de pages lues, ainsi qu'un peu la couverture des faits clés ;
- **structure la réponse** : niveaux de certitude, tableau d'audit, traçabilité. Ces apports n'ont pas été mesurés ici, par décision (niveau 3 non retenu).

Son intérêt démontré tient donc à la **vérifiabilité** de la réponse plus qu'à sa justesse, pour un coût 1,6 à 2 fois supérieur (recherches web comprises). Une évaluation sur des questions plus difficiles (sources rares, controverses, données contradictoires) serait nécessaire pour tester un gain d'exactitude.
