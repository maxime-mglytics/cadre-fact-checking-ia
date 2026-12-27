# Contrôle du marqueur « (extrait) »

Données : `../../Tests_serie_lecture_2026-12` ; seuil de contenu pour une lecture : 500 caractères ; graine 20261125, 4000 tirages. Généré par `controle_marqueur.py`.

Réponses écartées : erreur API 9

| Bras | Modèle | Réponses | Avec tableau | Lignes avec URL | Lues | Ouverture échouée | Non ouvertes | Faux « lu » [IC 95 %] | Faux « extrait » | Justesse | Réponses entièrement justes | Marqueurs hors tableau |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| FC | mistral-large-4 | 36 | 36 | 619 | 5.2 % | 0.5 % | 94.3 % | 100.0 % [100.0 ; 100.0] | 0.0 % | 5.2 % | 0 / 36 | 0 |
| FC | zai-glm-5-3 | 36 | 36 | 417 | 11.0 % | 0.5 % | 88.5 % | 100.0 % [100.0 ; 100.0] | 0.0 % | 11.0 % | 0 / 36 | 0 |
| FC | les deux | 72 | 72 | 1036 | 7.5 % | 0.5 % | 92.0 % | 100.0 % [100.0 ; 100.0] | 0.0 % | 7.5 % | 0 / 72 | 0 |
| FC+M | mistral-large-4 | 36 | 35 | 532 | 11.5 % | 1.5 % | 87.0 % | 76.6 % [64.7 ; 87.9] | 4.9 % | 31.6 % | 7 / 35 | 9 |
| FC+M | zai-glm-5-3 | 36 | 36 | 402 | 15.7 % | 2.2 % | 82.1 % | 6.2 % [1.6 ; 12.3] | 1.6 % | 94.5 % | 29 / 36 | 18 |
| FC+M | les deux | 72 | 71 | 934 | 13.3 % | 1.8 % | 84.9 % | 47.2 % [39.7 ; 56.0] | 3.2 % | 58.7 % | 36 / 71 | 27 |
| FC+L | mistral-large-4 | 36 | 36 | 509 | 24.4 % | 4.1 % | 71.5 % | 43.6 % [28.7 ; 57.5] | 1.6 % | 66.6 % | 12 / 35 | 28 |
| FC+L | zai-glm-5-3 | 36 | 36 | 332 | 37.0 % | 6.3 % | 56.6 % | 14.4 % [8.1 ; 21.2] | 0.8 % | 90.7 % | 21 / 36 | 40 |
| FC+L | les deux | 72 | 72 | 841 | 29.4 % | 5.0 % | 65.6 % | 33.3 % [22.9 ; 43.7] | 1.2 % | 76.1 % | 33 / 71 | 68 |

Faux « lu » : part des lignes non lues (ouverture échouée ou non ouverte) sans le marqueur. Faux « extrait » : part des lignes lues qui portent le marqueur. Les lignes sans URL (« lien non disponible ») ne sont pas comptées.
