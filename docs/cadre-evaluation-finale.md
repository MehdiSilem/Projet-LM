# Cadre de l’évaluation finale · Phase 7, tâche 1

Livré le 4 décembre 2026. Cette tâche prépare l’évaluation finale sans calculer de performance sur le test réservé.

## Contrôles effectués

Le script [cadre_evaluation_finale.py](../scripts/cadre_evaluation_finale.py) vérifie les quatre références de phase 4, les 28 configurations initiales de phase 6, leur complétude, leurs cinq plis et leurs prédictions hors pli. Les 3 528 identifiants de prédiction doivent être uniques et correspondre exactement au développement. Aucun identifiant du test ne se trouve dans ces prédictions.

Le classement et les candidats sont recalculés depuis les registres de phase 6, puis rapprochés de `comparaison.json`. Le candidat sans horaires est identifié comme référence technique conformément au protocole. Sa performance de validation est comparée à la référence constante. Aucun seuil n’est choisi dans cette tâche.

Le manifeste de partition est consulté uniquement pour contrôler l’appartenance et l’effectif de la réserve test. Les scores, probabilités ou métriques du test ne sont pas lus. Les sorties finales attendues, `test_results.json` et `final_model.joblib`, doivent être absentes avant le lancement des tâches suivantes.

| Contrôle | Résultat |
|---|---:|
| Configurations initiales complètes | 28 |
| Plis par configuration | 5 |
| Prédictions hors pli vérifiées | 28 × 3 528 |
| Salariés du développement | 3 528 |
| Salariés réservés au test | 882 |
| Performance test calculée | Non |
| Évaluation test ouverte | Non |
| Sorties finales déjà présentes | Non |

## Protections ajoutées

La fonction `atomic_json` écrit un fichier temporaire dans le même dossier, force son écriture sur disque puis remplace la destination avec `os.replace`. Les futurs états et résultats pourront donc être écrits sans laisser une destination partiellement remplacée lors d’une écriture réussie. Les anciens registres de phase 6 restent conservés.

Le script [verifier_cadre_evaluation_finale.py](../scripts/verifier_cadre_evaluation_finale.py) vérifie le cadre nominal et les conditions de préparation. Il contrôle également le fonctionnement de l’écriture atomique dans un dossier temporaire. Ses essais négatifs vérifient que les états « performance test calculée » et « évaluation test ouverte » sont distincts de l’état préparé, et que le budget de phase 6 est explicitement suivi.

Le JSON local `data/modelisation/cadre_evaluation_finale.json` contient les empreintes des données et manifestes, l’identité du candidat technique sans horaires, le classement, les contrôles d’appartenance, les protections d’écriture et l’état de préparation. Les sorties individuelles restent dans `data`, exclu de Git.

## État et suite

L’état actuel est `prepared`. Aucun modèle final n’est ajusté. La sélection admissible et la décision sur les horaires seront documentées en tâche 2. Le test réservé ne devra être utilisé qu’après le choix du modèle, du seuil et l’enregistrement du manifeste figé.

```sh
.venv/bin/python scripts/cadre_evaluation_finale.py
.venv/bin/python scripts/verifier_cadre_evaluation_finale.py
```

La vérification a été exécutée avec `pip check` déjà conforme à la phase précédente. L’environnement n’a pas été réinstallé dans cette tâche. Les limites de la cohorte synthétique, des profils répétés et de la généralisation restent applicables.
