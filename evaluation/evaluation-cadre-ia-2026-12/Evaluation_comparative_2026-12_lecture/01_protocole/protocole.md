# Protocole du test de décembre : règle de lecture des pages et marqueur « (extrait) »

**Statut : validé par Maxime Goelff le 02/12/2026 (« Oui, fige et lance »), propositions retenues telles quelles (FC seul, seuils du plan d'analyse, 1 essai à la fois), et figé le même jour avant tout appel.** Empreintes SHA-256 dans `empreintes_sha256.txt`, copies des versions testées dans `versions_testees/`. Toute modification ultérieure est un écart daté, consigné en fin de document. La collecte elle-même attend encore l'accord de Maxime, après une simulation et l'annonce du coût.

Préparé le 02/12/2026 par la session Claude Code, à la demande de Maxime, d'après l'analyse du 26/11/2026 (recommandation 2 et addendum, point 4) et l'annonce publiée sur https://mglytics.be/evaluation_cadre_ia (« test prévu en décembre 2026 »).

## 1. Question

La section « Références » de FC demande des sources « effectivement consultées » et le lien de « la page consultée », sans dire ce que « consulter » veut dire. Avec FC, seules 23 % des affirmations sourcées s'appuient sur une page ouverte (Large 4 : 7 %), et le tableau d'audit présente de la même façon une page lue et un extrait de recherche.

1. **Le marqueur seul** rend-il le tableau d'audit honnête (chaque source non lue signalée « (extrait) »), sans surcoût ?
2. **La règle de lecture, avec le marqueur**, fait-elle lire davantage de pages, à quel coût, et sans perte d'exactitude ?

## 2. Plan

| Facteur | Modalités |
|:--|:--|
| Questions | Les 12 questions de 2026-11 et du test A (`_outils/prompts.txt`, inchangé) |
| Bras | 3 : FC, FC+M, FC+L (§ 3), collectés dans la même commande, entrelacés dans un ordre tiré au hasard |
| Modèles | 2 : `zai-glm-5-3` et `mistral-large-4` (API Conversations de Mistral) |
| Répétitions | 3 par question, bras et modèle (comme le test A) |
| Total | 12 × 3 × 2 × 3 = **216 essais** |

Faire passer FC dans la même collecte que ses variantes neutralise la variation d'une collecte à l'autre, constatée sur Large 4 (analyse du 26/11, addendum, point 1).

## 3. Bras

Les variantes reprennent FC v2026.11.24 octet pour octet, sauf l'en-tête YAML (nom, description, version « 2026.12-test », non envoyés au modèle) et un ajout à la fin de la puce « Références » (section 2). Rien n'est retiré.

| Label au banc | Bras | Fichier | Caractères envoyés | SHA-256 du texte envoyé |
|:--|:--|:--|--:|:--|
| `fact-checking-ia` | FC, skill actuelle | `MgLytics/skills/cadre-fact-checking-ia.zip` (`SKILL.md`) | 11 196 | `289adb02e7c3…` (identique au test A et à 2026-11) |
| `fact-checking-ia-marqueur` | FC+M, marqueur seul | `_outils/cadres_variantes/cadre-fact-checking-ia-marqueur.md` | 11 267 | `3bb6f100a26c…` |
| `fact-checking-ia-lecture` | FC+L, règle de lecture et marqueur | `_outils/cadres_variantes/cadre-fact-checking-ia-lecture.md` | 11 422 | `4db1bf206883…` |

**Texte ajouté**, après « Si le lien n'est pas disponible, écris « lien non disponible ». » :

- FC+M : « Si la page n'a pas été ouverte, signale « (extrait) » après la source. »
- FC+L : « Pour chaque fait majeur (chiffre, date, règle, résultat d'étude), ouvre au moins une page qui l'étaie : un extrait de résultat de recherche ne suffit pas. Si la page n'a pas été ouverte, signale « (extrait) » après la source. »

La règle de lecture reprend la règle 2 de R et R+ (« ouvre au moins une page qui l'étaie »), précisée par la phrase sur l'extrait (analyse du 26/11, addendum, point 4). Le marqueur suit la formulation retenue avec Maxime le 02/12/2026 : il porte sur ce qui a été fait (« n'a pas été ouverte »), non sur ce qui était possible.

**Écart à l'annonce du site, tranché le 02/12/2026** : le site annonce le test du « cadre complet » (FC + `sources-academiques`) augmenté de la règle. La règle se place dans FC, la skill d'usage courant, et vaudra donc aussi pour le cadre complet. Retenu : tester FC seul et ajuster la phrase du site, plutôt que d'ajouter un quatrième bras (environ 30 $ de plus).

## 4. Paramètres techniques

Identiques au test A, sauf la date et le parallélisme :

- Banc : `_outils/lancer_tests_mistral_v3.py`, inchangé. La réponse du modèle n'est jamais modifiée.
- API `POST /v1/conversations`, outil `web_search` ; `reasoning_effort: high`, `max_tokens: 64000` ; `store: false`.
- Date transmise : le jour du lancement, figée pour toute la collecte (`--date`).
- Ordre : question, modèle, répétition ; dans chaque répétition, ordre des 3 bras tiré au hasard (graine 20261125).
- **1 essai à la fois** (retenu) : le test A, à 2 essais simultanés, a perdu 2 essais sur une limite de débit de la recherche web (HTTP 429), et FC+L ouvrira davantage de pages. Durée estimée : 6 à 7 h, à lancer le soir. Alternative : 2 essais simultanés, environ 3,5 h.
- Relance unique d'un essai sans réponse finale ; erreur API conservée, l'essai n'est ni relancé ni remplacé.
- Données brutes : `Tests_serie_lecture_2026-12/` (créé au lancement).

Commande prévue (depuis `_outils`) ; la simulation est la même commande avec `--simulation` :

```
python lancer_tests_mistral_v3.py --racine ../Tests_serie_lecture_2026-12 --repetitions 3 --date AAAA-MM-JJ --parallele 1 --cadres ../../../skills/cadre-fact-checking-ia.zip cadres_variantes/cadre-fact-checking-ia-marqueur.md cadres_variantes/cadre-fact-checking-ia-lecture.md --bras fact-checking-ia,fact-checking-ia-marqueur,fact-checking-ia-lecture --oui
```

## 5. Coût estimé (à réannoncer avant le lancement)

**Simulation du banc** (`simulation_banc.txt`, référence : journal du test A, facteur de facture 1,09 observé sur le test A) : 74,77 $ [56,98 ; 74,77]. Elle sous-estime FC+L : un bras inconnu y est estimé au niveau de FC, alors que la règle de lecture fait ouvrir des pages, chacune facturée comme une recherche (0,03 $).

**Estimation ajustée**, d'après les coûts réels par essai du test A (jetons + recherches) :

| Bras | Hypothèse | Essais | Coût (bas – central – haut) |
|:--|:--|--:|--:|
| FC | observé au test A (Large 4 : 0,417 $ ; GLM : 0,218 $) | 72 | 22,9 $ |
| FC+M | comme FC, jusqu'à +10 % | 72 | 22,9 – 22,9 – 25,2 $ |
| FC+L | entre FC et R+ ; central = R+ (Large 4 : 0,585 $ ; GLM : 0,286 $) ; haut = R+ + 25 % | 72 | 22,9 – 31,4 – 39,2 $ |
| Total | | 216 | 68,6 – 77,1 – 87,2 $ |
| **Total corrigé de l'écart facture/estimation du test A (× 1,09)** | | | **75 – 84 – 95 $** |

Facteur 1,09 : facture du test A (122,29 $) rapportée à l'estimation jetons + recherches de ses propres essais (112,40 $). Budget Mistral de décembre : 300 $.

## 6. Écarts au plan

(Aucun à la date du gel.)
