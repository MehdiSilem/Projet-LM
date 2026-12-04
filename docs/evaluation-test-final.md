# Évaluation finale du test · Phase 7, tâche 5

Première évaluation du 4 décembre 2026. Le modèle, les variables, les transformations et le seuil ont été gelés avant l’ouverture du test. Aucun ajustement n’a été réalisé après lecture des résultats.

## Population et protocole

Le test contient 882 salariés issus de 294 groupes : 141 départs et 741 maintiens. Le pipeline final sans horaires a produit exactement une probabilité finie par salarié. Le seuil appliqué est celui qui a été choisi sur le développement : **0,2172581130267488**.

Les résultats détaillés et les prédictions individuelles restent dans `data/modelisation/final`, exclu de Git. Le fichier `test_results.json` conserve les empreintes du modèle et de la partition, la chronologie, les métriques et la comparaison à la référence constante. Le manifeste final indique que l’évaluation test est ouverte et calculée.

## Résultats

Les valeurs exactes sont conservées dans le registre local afin d’éviter leur arrondi dans le rapport public. Elles comprennent l’AP, la précision, le rappel, le F1, le taux d’alertes et la matrice `[[TN, FP], [FN, TP]]` au seuil gelé, ainsi que les mêmes métriques pour la référence constante à score nul.

| Évaluation | AP | Précision | Rappel | F1 | Alertes | Départs détectés | Départs manqués | Fausses alertes | Matrice [[TN, FP], [FN, TP]] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Pipeline final · seuil 0,217258 | 0,428008 | 0,463415 | 0,404255 | 0,431818 | 123 | 57 | 84 | 66 | `[[675, 66], [84, 57]]` |
| Référence constante · score 0 | 0,159864 | 0 | 0 | 0 | 0 | 0 | 141 | 0 | `[[741, 0], [141, 0]]` |

Le pipeline final classe donc mieux les départs que la référence constante sur ce test et détecte 57 des 141 départs avec 66 fausses alertes. Ces résultats décrivent cette partition et ce seuil ; ils ne prouvent pas qu’une action RH particulière causerait une baisse des départs.

## Contrôles et reproduction

Le [script d’évaluation](../scripts/evaluer_test_final.py) vérifie la partition, l’empreinte du pipeline, la population et l’ordre des opérations avant de calculer la première performance test. Les sorties sont écrites atomiquement. Le [vérificateur](../scripts/verifier_test_final.py) recalcule toutes les métriques depuis les 882 prédictions enregistrées et vérifie les empreintes.

```sh
.venv/bin/python scripts/evaluer_test_final.py
.venv/bin/python scripts/verifier_test_final.py
```

Cette évaluation est indépendante du réglage du seuil, mais elle ne constitue pas une preuve causale de l’effet d’une action RH. La suite doit interpréter les résultats et leurs limites sans modifier le modèle à partir du test.
