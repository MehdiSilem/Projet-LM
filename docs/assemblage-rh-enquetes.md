# Assemblage RH et enquêtes · Phase 3, tâche 2

Exécution vérifiée le 4 décembre 2026. La demande de passage à la tâche 2 accepte le schéma et les décisions proposés en tâche 1.

La table locale `data/interim/rh_enquetes.csv` contient 4 410 salariés et 29 colonnes. Les trois empreintes SHA-256 sont conformes à l’[inventaire](inventaire-sources.md). Chaque enquête a exactement les mêmes identifiants uniques que les RH.

| Étape | Lignes | Colonnes | Départs | Maintiens | Identifiants et cible individuelle |
|---|---:|---:|---:|---:|---|
| Source RH | 4 410 | 24 | 711 | 3 699 | Référence |
| Ajout enquête manager | 4 410 | 26 | 711 | 3 699 | Identiques à la référence |
| Ajout enquête salariés | 4 410 | 29 | 711 | 3 699 | Identiques à la référence |

Une vérification indépendante compare chaque cellule de sortie à sa source par EmployeeID. Toutes les valeurs concordent. Les profils répétés gardent leurs identifiants distincts et les marqueurs NA sont conservés dans cette sortie intermédiaire. Les types et valeurs manquantes seront préparés en tâche 3.

## Reproduction

Depuis la racine du dépôt, exécuter `python3 scripts/assembler_rh_enquetes.py`. Le script utilise Python standard, vérifie les empreintes, les clés, les collisions de colonnes et la population après chaque jointure. Il trie les lignes par identifiant et remplace atomiquement le fichier de sortie après les contrôles.

Empreinte SHA-256 de la sortie vérifiée `079ab4feef61b6290e73adb05b54208c94d02e397315da5562257e229985da21`.

La sortie individuelle reste dans le dossier data exclu du suivi Git. Le [script](../scripts/assembler_rh_enquetes.py) et ce rapport assurent la traçabilité de l’assemblage.
