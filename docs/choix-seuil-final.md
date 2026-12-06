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

### Sensibilité à la capacité de traitement des alertes

Chaque scénario ci-dessous choisit, parmi les seuils déjà calculés sur les 3 528 prédictions hors pli du développement, celui qui maximise le rappel sans dépasser le plafond indiqué. Les scores identiques produisent des alertes par groupes, ce qui explique que le plafond ne soit pas toujours atteint. Ces résultats illustrent un compromis de capacité ; le seuil final et les résultats du test demeurent ceux de l'évaluation initiale.

| Capacité envisagée | Plafond d’alertes | Seuil | Alertes | Départs détectés | Fausses alertes | Départs manqués | Précision | Rappel |
|---|---|---|---|---|---|---|---|---|
| 5 % | 176 | 0,318487 | 167 | 84 | 83 | 486 | 50,3 % | 14,7 % |
| 10 % | 352 | 0,259411 | 350 | 152 | 198 | 418 | 43,4 % | 26,7 % |
| 15 % | 529 | 0,217258 | 524 | 200 | 324 | 370 | 38,2 % | 35,1 % |
| 20 % | 705 | 0,194889 | 690 | 225 | 465 | 345 | 32,6 % | 39,5 % |

À 5 % de capacité, 84 départs sont détectés et 83 fausses alertes sont produites. À 20 %, 225 départs sont détectés, avec 465 fausses alertes. Le choix dépendrait de la capacité RH, des conséquences des erreurs et des garanties d'usage individuel. Ces éléments n'ont pas été fixés pour un déploiement réel. Le scénario à 15 % retrouve le seuil retenu par la règle F1 du projet.
