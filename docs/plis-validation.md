# Plis de validation · Phase 4, tâche 4

Construction vérifiée le 4 décembre 2026 sur les 3 528 salariés et 1 176 groupes du développement.

## Méthode

La méthode `stratified_group_sha256_round_robin_v1` utilise la graine 42. Dans chaque strate, elle classe les groupes par SHA-256 du texte `42|cv|group_id`, avec group_id comme départage, puis les affecte cycliquement aux plis 1 à 5. Les 190 groupes de départs se répartissent en 38 par pli. Les 986 groupes de maintiens se répartissent en 198 pour le pli 1 et 197 pour chacun des autres.

Chaque salarié reçoit un numéro unique de pli de validation. Pour un pli donné, son entraînement est le complément de sa validation dans le développement. Les mêmes affectations serviront à tous les modèles et variantes avec ou sans horaires.

## Effectifs contrôlés

| Pli | Salariés entraînement | Groupes entraînement | Départs entraînement | Maintiens entraînement | Salariés validation | Groupes validation | Départs validation | Maintiens validation | Départs en validation |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 820 | 940 | 456 | 2 364 | 708 | 236 | 114 | 594 | 16,1017 % |
| 2 | 2 823 | 941 | 456 | 2 367 | 705 | 235 | 114 | 591 | 16,1702 % |
| 3 | 2 823 | 941 | 456 | 2 367 | 705 | 235 | 114 | 591 | 16,1702 % |
| 4 | 2 823 | 941 | 456 | 2 367 | 705 | 235 | 114 | 591 | 16,1702 % |
| 5 | 2 823 | 941 | 456 | 2 367 | 705 | 235 | 114 | 591 | 16,1702 % |

## Reproduction et preuves

Exécuter `python3 scripts/construire_plis.py`. Le [script](../scripts/construire_plis.py) vérifie les empreintes de la table et de la partition réservée. Les cibles sont sélectionnées uniquement pour les identifiants du développement. Le manifeste local `data/partitions/plis_validation.json` contient les affectations individuelles, la méthode, les empreintes et les effectifs agrégés. Il reste dans le dossier exclu de Git.

Empreinte SHA-256 du manifeste `77acf329d4732b3ff876c8e2c816ec1f9fdb131bffc7c071664e0fee9eaad913`.

Les contrôles indépendants confirment les propriétés suivantes.

- Chaque salarié du développement figure une fois en validation et quatre fois en entraînement.
- Aucun salarié du test ne figure dans les plis.
- Aucun salarié ni groupe, selon les deux clés de profils, ne traverse entraînement et validation au sein d’un pli.
- Les deux classes sont présentes dans les dix sous-ensembles.
- L’ordre des entrées ne modifie pas le manifeste.
- Remplacer les cibles du test en mémoire ne modifie pas le résultat.
- Une nouvelle exécution produit un manifeste identique octet par octet.
- Le manifeste développement/test conserve son contenu initial.

Les groupes de taille trois et de cible homogène constituent les conditions vérifiées de cette méthode. Les transformations apprises seront ajustées dans les seuls sous-ensembles d’entraînement selon les règles à détailler en tâche 5. La dispersion des scores entre plis devra être interprétée en tenant compte du chevauchement de leurs entraînements.
