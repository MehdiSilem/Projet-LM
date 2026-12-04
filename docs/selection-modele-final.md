# Sélection du modèle admissible · Phase 7, tâche 2

Décision du 4 décembre 2026. La sélection porte uniquement sur les résultats de validation du développement. Aucune performance du test réservé n’a été calculée et aucun seuil n’a été choisi.

## Résultats techniques comparés

| Candidat | Configuration | AP moyenne | AP hors pli | Écart-type des plis |
|---|---|---:|---:|---:|
| Meilleur sans horaires | Forêt, profondeur 5, feuille minimale 1, poids uniformes | 0,364229 | 0,339057 | 0,067822 |
| Meilleur avec horaires | Forêt, profondeur 5, feuille minimale 1, poids uniformes | 0,425378 | 0,408592 | 0,078516 |

Le candidat avec horaires est techniquement premier dans le classement global. Son gain d’AP moyenne par rapport au meilleur candidat sans horaires est de **0,061149**. Ces résultats proviennent de la validation groupée du développement. Ils ne constituent pas une preuve causale ni une décision d’usage des données de présence.

## Décision d’admissibilité

Le protocole de phase 4 prévoit que le candidat avec horaires ne peut remplacer la référence sans horaires qu’après un arbitrage éthique documenté sur l’usage des horaires. Aucun arbitrage autorisant cet usage n’est présent dans les décisions du projet à cette étape. Conformément à cette règle, le modèle admissible retenu pour la suite est donc :

**Forêt aléatoire sans horaires, profondeur maximale 5, feuille minimale 1, poids uniformes, 300 arbres, critère Gini, `max_features=sqrt`, bootstrap activé, graine 42 et un processus.**

La décision ne signifie pas que l’amplitude est sans intérêt technique. Elle signifie que son utilisation en décision RH reste suspendue à l’arbitrage prévu. Le candidat avec horaires et son gain sont conservés comme comparaison documentée.

## Identifiants et traçabilité

| Élément | Identifiant |
|---|---|
| Configuration retenue | `c31f57e968b93ab2` |
| Exécution de validation | `20261204T215552Z-17cb016d` |
| Chemin du registre | `data/modelisation/runs/c31f57e968b93ab2/20261204T215552Z-17cb016d` |
| Candidat technique avec horaires | `07321ce46d3d3336` |
| Référence constante | `91b52dd31931ff72` |

La décision est enregistrée dans `data/modelisation/selection_modele_final.json`, avec les résumés de validation, le statut de l’arbitrage, les identifiants et l’état du test. L’écriture est atomique. Le fichier confirme `threshold_selected=false`, `test_performance_calculated=false` et `test_evaluation_opened=false`.

## Contrôles de fin de tâche

Le vérificateur [verifier_selection_modele.py](../scripts/verifier_selection_modele.py) recalcule les candidats depuis les 28 registres, confirme la sélection sans horaires, vérifie que le seuil n’est pas encore choisi et vérifie l’absence des sorties finales. Le cadre de tâche 1 est relu avant la décision. Les résultats du test ne sont pas consultés.

```sh
.venv/bin/python scripts/selection_modele_final.py
.venv/bin/python scripts/verifier_selection_modele.py
```

La tâche 3 choisira le seuil à partir des 3 528 prédictions hors pli du modèle retenu. Le test restera fermé jusqu’au gel du seuil et du pipeline.
