# Choix du seuil · Phase 7, tâche 3

Décision du 4 décembre 2026. Le seuil est choisi uniquement sur les 3 528 probabilités hors pli du modèle admissible sans horaires. Le test réservé n’a pas été consulté et aucune performance test n’a été calculée.

## Règle appliquée

Les seuils candidats sont les scores distincts observés, complétés par 0 et une valeur strictement supérieure au score maximal. Un départ est prédit si le score est supérieur ou égal au seuil. Le F1 maximal est recherché ; à égalité à 0,000001 près, le moins d’alertes est retenu, puis le seuil le plus élevé.

## Résultat

| Situation | Seuil | Précision | Rappel | F1 | Alertes | Matrice [[TN, FP], [FN, TP]] |
|---|---:|---:|---:|---:|---:|---|
| Seuil retenu | 0,217258 | 0,381679 | 0,350877 | 0,365631 | 524 | `[[2634, 324], [370, 200]]` |
| Repère descriptif 0,5 | 0,5 | 0 | 0 | 0 | 0 | `[[2958, 0], [570, 0]]` |

Le seuil exact, le tableau complet des seuils candidats et les métriques sont conservés dans `data/modelisation/seuil_final.json`, exclu de Git car il contient les éléments individuels de développement. La figure [précision-rappel](figures/phase-07/precision-rappel-seuil.png) montre les deux points de comparaison.

Les métriques obtenues ici décrivent un réglage sur le développement déjà utilisé pour choisir le modèle. Elles ne constituent pas une estimation indépendante de généralisation. Le seuil devra être figé avant tout réajustement final et avant l’ouverture du test.

## Contrôles

Le script [choisir_seuil_final.py](../scripts/choisir_seuil_final.py) applique la règle à toutes les prédictions hors pli du candidat retenu et écrit atomiquement le résultat. Le script [verifier_seuil_final.py](../scripts/verifier_seuil_final.py) recalcule indépendamment le tableau, vérifie le choix et confirme l’absence de sortie finale et de performance test.

```sh
.venv/bin/python scripts/choisir_seuil_final.py
.venv/bin/python scripts/verifier_seuil_final.py
```

Le seuil retenu produit 200 départs détectés et 370 départs manqués, avec 324 fausses alertes. Au seuil 0,5, les 570 départs sont manqués ; l’AP reste identique car elle ne dépend pas du seuil. La tâche 4 peut maintenant figer les choix et ajuster un pipeline neuf sur l’ensemble du développement. Le test reste fermé.
