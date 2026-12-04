# Cadre d’exploration · Phase 5, tâche 1

Cadre établi le 4 décembre 2026. Le [notebook initial](../notebooks/05_exploration.ipynb) charge le développement à l’aide du [script partagé](../scripts/cadre_exploration.py). Les quatre empreintes de référence sont vérifiées avant sélection des lignes.

## Population vérifiée

| Contrôle | Résultat |
|---|---:|
| Salariés uniques sélectionnés | 3 528 |
| Groupes de profils | 1 176 |
| Départs | 570 |
| Maintiens | 2 958 |
| Salariés du test dans l’objet analysé | 0 |

Le chargeur lit la table source pour vérifier son empreinte et sélectionner les lignes. Il retourne seulement les enregistrements du développement, leurs groupes, leurs plis, le schéma et les contrôles agrégés. Les associations aux groupes et aux plis sont conservées dans des dictionnaires séparés des caractéristiques.

## Conventions de calcul

Le salarié est l’unité des descriptions. Chaque tableau précise la population, la variable, le nombre de valeurs disponibles et le nombre de valeurs manquantes. Les groupes de profils sont comptés lorsque la comparaison nécessite d’apprécier la diversité des observations.

Pour une modalité, le taux de départ est le nombre de départs parmi ses salariés divisé par son effectif total. Une modalité d’effectif nul aura un taux non calculable. Les valeurs manquantes constituent une rubrique explicite pour les tableaux catégoriels. Les résumés numériques utilisent les valeurs observées, avec leurs effectifs disponibles. Les futures imputations des modèles suivent le protocole de phase 4.

Les médianes et quartiles seront calculés sur les valeurs disponibles. La convention de quantile retenue sera l’interpolation linéaire entre positions ordonnées, avec position (n − 1) × q. Les définitions et unités suivront le dictionnaire, avec ses réserves.

Les notes ordinales suivent leur échelle sémantique. BusinessTravel suit Non-Travel, Travel_Rarely, Travel_Frequently. Les comparaisons de taux présentent des écarts en points de pourcentage. Les regroupements éventuels de valeurs continues seront définis indépendamment de la cible, avec leurs bornes, règle d’inclusion et gestion des ex æquo documentées.

## Conventions visuelles et interprétation

Les figures porteront un titre informatif en français, les unités, une légende et les effectifs nécessaires à leur lecture. Les taux auront une échelle en pourcentage cohérente entre panneaux comparables. Les barres d’effectifs ou de taux partiront de zéro. Les graphiques des départs et maintiens conserveront la même convention de couleurs, accompagnée de libellés lisibles.

Chaque commentaire reliera une observation chiffrée, son dénominateur, une hypothèse métier et ses limites. Les petits sous-groupes seront identifiés avec leur effectif et interprétés prudemment. La similarité des profils limite l’indépendance des observations. Une éventuelle estimation d’incertitude devra tenir compte des groupes.

Les sorties destinées à être partagées seront agrégées. Les identifiants individuels et détails locaux restent dans data. Age, Gender et MaritalStatus gardent leur rôle descriptif et d’examen des biais défini dans le protocole.

## Exécution vérifiée

Depuis la racine du dépôt, exécuter `python3 scripts/cadre_exploration.py` pour reproduire les contrôles. Le notebook peut être lancé depuis la racine du projet ou depuis notebooks avec un noyau Python 3. Ses cellules utilisent Python standard.

Les cellules de code initiales ont été exécutées séquentiellement dans un espace Python vierge et leurs sorties agrégées enregistrées. Les deux répertoires de lancement ont été vérifiés. En tâche 2, un environnement local .venv a été installé et le notebook enrichi a été exécuté dans un noyau Jupyter. Les dépendances directes sont consignées dans requirements.txt.

La tâche 2 enrichira ce notebook avec la description des distributions et de la disponibilité des variables.

## Environnement pour poursuivre

Depuis la racine du projet, créer l’environnement avec `python3 -m venv .venv`, puis installer les dépendances avec `.venv/bin/python -m pip install -r requirements.txt`. Sélectionner le Python de .venv comme noyau dans l’éditeur de notebooks. Le script descriptif utilise cet environnement pour générer les trois figures.
