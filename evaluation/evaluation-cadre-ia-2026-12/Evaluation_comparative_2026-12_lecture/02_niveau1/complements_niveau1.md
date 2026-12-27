# Compléments au niveau 1 (hors commandes du plan)

Généré le 04/12/2026 par `complements_niveau1.py` (depuis `02_niveau1` : `python -I complements_niveau1.py .`). Les rapports de coût M3 et L2 ne sont pas produits par les commandes du plan (§ 5) : ils sont calculés ici avec la fonction `bootstrap_rapport_cout` du script du test A, inchangé. La partie 3 est exploratoire.

```
lignes 225 sans erreurs 216 abouties 216

1. Descriptif sur les essais sans erreur
| Bras | Modèle | Essais | Abouties | Recherches / essai | Durée / essai | Coût / essai |
| FC | mistral-large-4 | 36 | 100 % | 12.4 | 157 s | 0.396 $ |
| FC | zai-glm-5-3 | 36 | 100 % | 5.8 | 43 s | 0.207 $ |
| FC | Tous | 72 | 100 % | 9.1 | 100 s | 0.302 $ |
| FC+M | mistral-large-4 | 36 | 100 % | 14.5 | 150 s | 0.457 $ |
| FC+M | zai-glm-5-3 | 36 | 100 % | 6.5 | 42 s | 0.226 $ |
| FC+M | Tous | 72 | 100 % | 10.5 | 96 s | 0.342 $ |
| FC+L | mistral-large-4 | 36 | 100 % | 18.1 | 163 s | 0.566 $ |
| FC+L | zai-glm-5-3 | 36 | 100 % | 8.7 | 53 s | 0.294 $ |
| FC+L | Tous | 72 | 100 % | 13.4 | 108 s | 0.430 $ |

2. Rapports de coût (bootstrap sur les questions, graine 20261125 )
  FC+M ÷ FC : 1.133 [1.044 ; 1.209]  (seuil 1.1)
  FC+L ÷ FC : 1.425 [1.314 ; 1.553]  (seuil 1.4)
  mistral-large-4  FC+M ÷ FC : 1.153 [1.035 ; 1.257]
  mistral-large-4  FC+L ÷ FC : 1.428 [1.294 ; 1.588]
  zai-glm-5-3      FC+M ÷ FC : 1.094 [1.007 ; 1.173]
  zai-glm-5-3      FC+L ÷ FC : 1.420 [1.286 ; 1.576]

3. Exploratoire : faux « lu » selon le statut
  FC    mistral-large-4  non ouverte        lignes  584  sans marqueur  584  (100 %)
  FC    mistral-large-4  ouverture échouée  lignes    3  sans marqueur    3  (100 %)
  FC    mistral-large-4  sans URL           lignes    1  sans marqueur    1  (100 %)
  FC    zai-glm-5-3      non ouverte        lignes  369  sans marqueur  369  (100 %)
  FC    zai-glm-5-3      ouverture échouée  lignes    2  sans marqueur    2  (100 %)
  FC    zai-glm-5-3      sans URL           lignes    1  sans marqueur    1  (100 %)
  FC+L  mistral-large-4  non ouverte        lignes  364  sans marqueur  158  (43 %)
  FC+L  mistral-large-4  ouverture échouée  lignes   21  sans marqueur   10  (48 %)
  FC+L  zai-glm-5-3      non ouverte        lignes  188  sans marqueur   19  (10 %)
  FC+L  zai-glm-5-3      ouverture échouée  lignes   21  sans marqueur   11  (52 %)
  FC+L  zai-glm-5-3      sans URL           lignes    4  sans marqueur    3  (75 %)
  FC+M  mistral-large-4  non ouverte        lignes  463  sans marqueur  357  (77 %)
  FC+M  mistral-large-4  ouverture échouée  lignes    8  sans marqueur    4  (50 %)
  FC+M  mistral-large-4  sans URL           lignes    3  sans marqueur    3  (100 %)
  FC+M  zai-glm-5-3      non ouverte        lignes  330  sans marqueur   16  (5 %)
  FC+M  zai-glm-5-3      ouverture échouée  lignes    9  sans marqueur    5  (56 %)

   Réponses Large 4 sans aucun marqueur, par bras
  FC+M  mistral-large-4  réponses 35 ; sans aucun marqueur 24
  FC+M  zai-glm-5-3      réponses 36 ; sans aucun marqueur 0
  FC+L  mistral-large-4  réponses 36 ; sans aucun marqueur 9
  FC+L  zai-glm-5-3      réponses 36 ; sans aucun marqueur 3
```
