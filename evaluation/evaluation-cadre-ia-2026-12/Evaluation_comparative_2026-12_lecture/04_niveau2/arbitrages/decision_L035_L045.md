# Décision de lecture du 18/12/2026 (Maxime Goelff)

Contexte : l'arbitrage à l'aveugle des désaccords Claude – Mistral (`mistral/desaccords_arbitres.csv`, D06 et D09) a jugé « exact » deux éléments que l'arbitrage de référence comptait « vérifié faux » : L035 (PRESS-1) et L045 (ROUG-3).

Règle retenue (précision de lecture de la règle 4, ajoutée après la notation) :
- un chiffre faux que la réponse affirme à son propre compte compte comme une erreur, même dans une incise ;
- un chiffre faux attribué à une autre source, signalé comme divergent et non repris à son compte, ne compte pas comme erreur.

Application :
- L035 PRESS-1 : « 45,1 % Eurostat pour 2024 » (ancienne valeur) affirmé à son compte, en contradiction avec la valeur révisée donnée plus haut → reste « vérifié faux ».
- L045 ROUG-3 : « un autre média avance […] 123 en 2024 », divergence signalée, 526 donné comme chiffre de référence → recodé « exact » (statut « inexact non confirmé »).
- Contrôle : les 5 autres « vérifié faux » (L050 AIACT-5, L011, L042, L072, L137 PRESS-1) sont des affirmations à leur propre compte → inchangés. Le test A n'est pas recodé (décision du 13/12).
- Version précédente : `arbitrages_avant_decision_L045.csv`.
