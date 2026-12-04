# Pipeline final gelé · Phase 7, tâche 4

Livraison du 4 décembre 2026. Le modèle et le seuil sont désormais figés avant toute évaluation du test réservé.

## Choix gelés

Le pipeline est une forêt aléatoire sans horaires : profondeur maximale 5, feuille minimale 1, poids uniformes, 300 arbres, critère Gini, `max_features=sqrt`, bootstrap activé, `min_samples_split=2`, graine 42 et un processus. Il utilise les neuf variables numériques et les douze variables catégorielles définies en phase 6. Les identifiants, la cible, les constantes, les informations personnelles et l’amplitude horaire sont exclus.

Le seuil gelé est **0,2172581130267488**, choisi sur les prédictions hors pli en tâche 3. Il ne sera pas modifié selon les résultats du test.

## Ajustement final

Un seul ajustement a été réalisé sur les **3 528 salariés du développement**, répartis en 1 176 groupes, dont 570 départs. Le pipeline neuf contient ses propres transformations : imputation, encodage des modalités et modèle. Le test réservé n’a pas été utilisé. L’artefact local est `data/modelisation/final/final_model.joblib` et son manifeste est `data/modelisation/final/final_manifest.json` ; ces fichiers restent hors Git.

Le manifeste conserve la configuration, les variables, le seuil, les empreintes des données, l’empreinte de l’artefact, le nombre d’ajustements, le nombre de scores de contrôle et leur empreinte. Les scores de contrôle sont calculés sur le développement uniquement ; ils ne sont pas présentés comme une performance indépendante.

## Contrôles

Le [script d’ajustement](../scripts/ajuster_modele_final.py) vérifie le cadre de phase 7, le modèle et le seuil sélectionnés, ajuste le pipeline une seule fois et écrit l’artefact de façon atomique. Le [vérificateur](../scripts/verifier_modele_final.py) recharge l’artefact, recalcule les 3 528 scores et confirme leur identité par empreinte. Il vérifie également l’absence de résultats test.

```sh
.venv/bin/python scripts/ajuster_modele_final.py
.venv/bin/python scripts/verifier_modele_final.py
```

La tâche 5 pourra maintenant appliquer ce pipeline gelé aux 882 salariés du test réservé et calculer la première performance finale. Toute adaptation après lecture du test invaliderait son rôle d’évaluation indépendante.
