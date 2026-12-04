# Groupes de profils · Phase 4, tâche 2

Construction vérifiée le 4 décembre 2026 à partir de la table de référence du protocole.

## Méthode et reproduction

Exécuter `python3 scripts/construire_groupes.py`. Le [script](../scripts/construire_groupes.py) vérifie l’empreinte de la table et produit le manifeste local `data/partitions/groupes_profils.json`. Chaque salarié y possède un group_id principal et un group_id_22_fields de comparaison. Le dossier data reste exclu de Git.

Les champs RH sont identifiés par la provenance du schéma puis triés par nom. La clé principale utilise les 20 champs RH autres que EmployeeID, Attrition, NumCompaniesWorked et TotalWorkingYears. La clé de comparaison utilise les 22 caractéristiques RH autres que EmployeeID et Attrition. Les listes exactes sont enregistrées dans le manifeste. Les valeurs nulles restent nulles pour la comparaison à 22 champs.

L’identifiant de groupe est le SHA-256 d’une sérialisation JSON déterministe des couples nom de champ et valeur. La cible est consultée après construction pour contrôler la cohérence interne des groupes. Les identifiants de groupe servent aux partitions et sont exclus des prédicteurs.

## Résultats agrégés

| Contrôle | Clé principale, 20 champs | Clé de comparaison, 22 champs |
|---|---:|---:|
| Salariés couverts | 4 410 | 4 410 |
| Groupes | 1 470 | 1 498 |
| Groupes de taille 1 | 0 | 28 |
| Groupes de taille 2 | 0 | 28 |
| Groupes de taille 3 | 1 470 | 1 442 |
| Groupes avec cibles discordantes | 0 | 0 |
| Groupes composés uniquement de départs | 237 | 243 |
| Groupes composés uniquement de maintiens | 1 233 | 1 255 |

La clé de 22 champs subdivise 28 groupes principaux. Chaque groupe de comparaison appartient à un seul groupe principal. Les effectifs reproduisent exactement l’audit de phase 2.

## Vérification et décision

L’inversion de l’ordre des lignes conserve le résultat complet. L’inversion de toutes les cibles conserve exactement les affectations aux groupes. Un regroupement indépendant depuis general_data.csv retrouve les mêmes ensembles de salariés pour la clé principale.

Empreinte SHA-256 du manifeste livré `51bdf40547cf6f6672d29c6b4b57604ecbe2baf33939ffa36fff5b56298782fc`.

La clé de 20 champs est retenue pour construire les partitions conformément au protocole. Elle maintient ensemble les profils autrement identiques malgré des différences sur les deux variables RH comportant des valeurs manquantes. La similarité des profils ne démontre pas une erreur de duplication. Les 4 410 salariés restent présents dans la table.

La prochaine tâche réservera le test en répartissant ces groupes entiers et en contrôlant les proportions de classes.
