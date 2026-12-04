# Cadre de modélisation · Phase 6, tâche 1

Livré le 4 décembre 2026. Le cadre prépare les essais des tâches suivantes. Aucun modèle n’a été ajusté et aucune performance prédictive n’est revendiquée.

## Références et population

Le [chargeur commun](../scripts/cadre_exploration.py) contrôle les quatre empreintes de phase 4 avant de retourner les lignes du développement. Le [cadre de modélisation](../scripts/cadre_modelisation.py) vérifie les variantes et résume les cinq plis. La reconstruction des trois manifestes par verifier_protocole.py donne des fichiers identiques et confirme la disjonction des deux clés de profils.

| Contrôle | Résultat |
|---|---:|
| Salariés du développement | 3 528 |
| Groupes de profils | 1 176 |
| Départs / maintiens | 570 / 2 958 |
| Salariés du test parmi les lignes analysées | 0 |
| Validation du pli 1 | 708 salariés, 114 départs |
| Validation de chacun des plis 2 à 5 | 705 salariés, 114 départs |
| Variables sans / avec horaires | 21 / 22 |

Les champs personnels, identifiants, constantes et contrôles de couverture conservent leurs exclusions du protocole. Les listes numériques et catégorielles sont explicites dans le cadre. Le notebook initial [06_modelisation.ipynb](../notebooks/06_modelisation.ipynb) charge et présente les références, versions et effectifs, puis enregistre le cadre local.

## Renforcement des contrôles de phase 5

Le [contrat de structure](../scripts/structure_exploration.py) impose cinq agrégats, cinq rapports et douze figures. Il contrôle les champs attendus, les niveaux d’enquête, les modalités RH, les distributions par cible, les classes d’amplitude, les 55 paires uniques de corrélations et les 48 cellules des trois croisements. Le vérificateur utilise cet inventaire avant les contrôles numériques et la reconstruction.

Les [essais négatifs](../scripts/verifier_structure_exploration.py) vérifient 13 rejets : agrégat absent, champ absent, niveau absent ou dupliqué, corrélations vides, paire absente ou dupliquée, croisements vides, cellule absente ou dupliquée, puis absence d’un JSON, d’un rapport et d’une figure. Ces essais utilisent des copies temporaires ou en mémoire. La livraison reste intacte.

Résultats : structure nominale acceptée, 13 altérations rejetées, contrôle numérique réussi, puis 22 fichiers reproduits à l’identique dans un dossier temporaire avec noyau neuf. Le défaut d’exhaustivité constaté à la revue de phase 5 est corrigé pour ces collections. Le contrôle des références altérées continue de réussir.

## Environnement et paramètres d’exécution

Les versions installées sont enregistrées dans le JSON du cadre et les dépendances directes sont fixées dans [requirements.txt](../requirements.txt). Environnement Python 3.15, NumPy 2.5.5, SciPy 1.18.1 et scikit-learn 1.9.1. L’installation et les imports ont réussi, et pip check ne signale aucune incompatibilité. La compatibilité des ajustements effectifs sera vérifiée lors des tâches de pipelines et de modèles.

Graine fixée à 42. Les futurs essais utiliseront un processus (`n_jobs=1`) et une limite de un thread natif pour les calculs BLAS/OpenMP, à appliquer avec threadpoolctl autour des ajustements. Ces paramètres visent une exécution reproductible et un coût maîtrisé. Leur application sera contrôlée dans le moteur d’évaluation de tâche 3.

La documentation incluse dans scikit-learn 1.9.1 indique que `l1_ratio=0.0` représente une régularisation L2 et que le paramètre penalty est déprécié. La recette de régression utilisera donc `l1_ratio=0.0`, `solver='lbfgs'`, `tol=0.0001`, `max_iter=2000` et `fit_intercept=True`. Cette correspondance d’API conserve la méthode fixée en phase 4. La grille C et les poids seront implémentés lors des tâches prévues. Aucun appel à fit n’a été effectué dans cette tâche.

## Sorties prévues et traçabilité

| Sortie | Contenu et destination |
|---|---|
| Cadre actuel | data/modelisation/cadre_modelisation.json : empreintes, population, plis, versions, variantes et budget. L’indicateur completed_fits=0 décrit cette livraison initiale. |
| Registre d’essais à construire | Identifiant stable de configuration et d’exécution, paramètres, variante, pli, statut, versions, empreintes, durées, avertissements, dimensions et ressources. Distinguer recherche, reprise et reproduction. |
| Prédictions hors pli à construire | Une probabilité de départ et un pli par salarié et par configuration complète. Données individuelles uniquement dans data/modelisation. |
| Rapports à construire | Résultats agrégés, comparaison des modèles et horaires, figures et revue finale dans docs. |
| Objets de modèles éventuels | Objets locaux dans data/modelisation, avec versions et empreintes associées. |

Le budget reste 28 configurations, 140 ajustements initiaux et cinq évaluations de référence. Les tâches suivantes mettront en œuvre les pipelines puis l’évaluation. La sélection du seuil, le réajustement final et le test réservé relèvent de la phase 7. Le répertoire data reste ignoré par Git.

## Commandes de vérification

```sh
.venv/bin/python -m pip check
.venv/bin/python scripts/verifier_structure_exploration.py
.venv/bin/python scripts/verifier_protocole.py
.venv/bin/python scripts/verifier_exploration.py
.venv/bin/python scripts/cadre_modelisation.py
```

Le notebook initial a été exécuté dans un noyau neuf et validé au format nbformat. Les réserves sur les dates des données, les données synthétiques, l’éthique des horaires et la généralisation restent applicables. L’installation n’a pas été testée sur une autre machine et toutes les dépendances transitives ne sont pas verrouillées. Les livrables sont locaux, sans publication Git dans cette tâche.
