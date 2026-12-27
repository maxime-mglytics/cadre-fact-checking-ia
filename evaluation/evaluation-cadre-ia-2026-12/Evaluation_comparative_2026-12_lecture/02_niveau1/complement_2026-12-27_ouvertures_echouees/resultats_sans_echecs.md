# Part des affirmations appuyées sur une page ouverte, sans les ouvertures échouées

Complément du 27/12/2026, fait après coup : il ne figurait pas au plan d'analyse. Le résultat principal reste celui du plan (toutes les ouvertures). Généré par `recalcul_sans_echecs.py`.

## Ouvertures échouées

| Bras | Ouvertures | Échecs |
|:--|--:|--:|
| FC | 87 | 10 |
| FC+M | 166 | 23 |
| FC+L | 323 | 73 |
| Total | 576 | 106 |

| Cause | Échecs |
|:--|--:|
| robots refusés ou contenu illisible | 90 |
| page de contrôle anti-robot | 9 |
| délai dépassé | 4 |
| site injoignable | 3 |

## Toutes les ouvertures (contrôle : chiffres déjà publiés)

| Bras | mistral-large-4 | zai-glm-5-3 | Tous |
|:--|--:|--:|--:|
| FC | 11.9 % | 39.9 % | 24.2 % |
| FC+M | 29.8 % | 52.4 % | 39.4 % |
| FC+L | 48.9 % | 77.2 % | 61.1 % |

| Comparaison | Écart (points) | IC 95 % |
|:--|--:|:--|
| FC+M − FC | +15.2 | [+4.7 ; +25.1] |
| FC+L − FC | +36.9 | [+24.6 ; +47.3] |

## Sans les ouvertures échouées

| Bras | mistral-large-4 | zai-glm-5-3 | Tous |
|:--|--:|--:|--:|
| FC | 11.2 % | 39.9 % | 23.8 % |
| FC+M | 27.4 % | 50.5 % | 37.1 % |
| FC+L | 43.6 % | 73.7 % | 56.6 % |

| Comparaison | Écart (points) | IC 95 % |
|:--|--:|:--|
| FC+M − FC | +13.3 | [+3.4 ; +23.3] |
| FC+L − FC | +32.8 | [+20.9 ; +42.8] |
