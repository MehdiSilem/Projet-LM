# Prétraitements · Phase 6, tâche 2

Livraison du 4 décembre 2026. Les [pipelines de prétraitement](../scripts/pretraitements.py) sont implémentés pour les variantes sans et avec horaires, pour la régression logistique et la forêt. Les contrôles ajustent les transformations sur les entraînements des plis. Aucun classifieur n’est entraîné dans cette tâche.

## Implémentation et utilisation

RHPreprocessor est un transformateur compatible avec BaseEstimator, TransformerMixin et le clonage de scikit-learn. La fonction make_preprocessing_pipeline construit un Pipeline neuf contenant ce transformateur. Une étape de classification pourra être ajoutée lors des tâches prévues. L’entrée est une séquence de dictionnaires représentant les lignes de la table validée.

```python
from pretraitements import make_preprocessing_pipeline

pipeline = make_preprocessing_pipeline(model='logistic', with_hours=False)
pipeline.fit(training_rows)
X_train = pipeline.transform(training_rows)
X_validation = pipeline.transform(validation_rows)
names = pipeline.get_feature_names_out()
diagnostics = pipeline.named_steps['preprocess'].diagnostics(validation_rows)
```

Les champs d’entrée sont explicitement sélectionnés depuis les listes du cadre : neuf mesures et douze catégories, avec une mesure supplémentaire pour la variante avec horaires. Les autres clés des lignes ne participent pas aux transformations. Les champs candidats absents, populations vides et valeurs infinies sont refusés. Les valeurs None et NaN sont traitées comme manquantes.

| Étape | Comportement livré |
|---|---|
| Mesures | Médiane des valeurs présentes de l’entraînement. Les médianes fractionnaires sont conservées. Colonne entièrement manquante remplacée par 0. |
| Catégories | Mode de l’entraînement. En cas d’égalité, plus petit code numérique ou premier libellé lexicographique. Colonne entièrement manquante remplacée par MANQUANT. |
| Encodage | OneHotEncoder, toutes les modalités apprises conservées, aucune catégorie de validation ajoutée au vocabulaire. Modalité inconnue transformée en bloc de zéros. |
| BusinessTravel | Ordre Non-Travel, Travel_Rarely, Travel_Frequently parmi les modalités présentes dans l’entraînement. |
| Régression logistique | StandardScaler sur les seules mesures imputées : moyenne et écart-type de population de l’entraînement, échelle 1 pour variance nulle. |
| Forêt aléatoire | Mesures imputées conservées dans leurs unités. |
| Colonnes binaires | Valeurs 0/1 conservées pour les deux modèles. |
| Traçabilité | Noms des colonnes et champ source correspondant, effectif d’entraînement, colonnes entièrement manquantes et comptes de valeurs inconnues par champ. |

Le mode est choisi avant conversion des codes catégoriels en libellés pour l’encodeur, afin de respecter l’ordre numérique en cas d’égalité. Les paramètres ajustés sont conservés dans le transformateur : médianes, modes, vocabulaire et éventuelle échelle. Transform et diagnostics n’actualisent pas ces paramètres. Les matrices retournées sont denses et finies, adaptées aux dimensions observées dans ce projet.

## Vérifications réalisées

La [commande de contrôle](../scripts/verifier_pretraitements.py) utilise des exemples artificiels ciblés et les cinq plis figés du développement.

Les exemples contrôlent une médiane fractionnaire de 2,5, une égalité lexicographique B/A, une égalité numérique 10/2, les replis des deux types de colonnes vides, une variance nulle et une catégorie absente de l’entraînement. Le bloc de cette catégorie est nul en validation, et son nombre d’occurrences est signalé. Les entrées invalides sont rejetées. Les données sources restent inchangées et le clonage produit un objet sans état appris.

Sur chacun des cinq plis, les deux variantes sont vérifiées pour chacun des deux modèles, soit 20 combinaisons. Les médianes, modes, vocabulaires, moyennes et variances sont rapprochés de calculs directs sur l’entraînement. Les groupes d’entraînement et de validation sont disjoints. Les noms et les correspondances des colonnes sont contrôlés, ainsi que l’identité de largeur entre entraînement et validation.

Les valeurs de validation sont ensuite remplacées par une distance extrême et un département inconnu. L’état sérialisé du transformateur reste identique avant et après transformation. Un nouveau prétraitement ajusté sur le même entraînement reproduit exactement la matrice de validation. L’ajout ou la modification de champs réservés ne change pas les transformations.

Résultats observés : 62 colonnes encodées sans horaires, 63 avec horaires, dans tous les plis et pour les deux modèles. Aucune colonne d’entraînement entièrement manquante ni modalité inconnue en validation réelle. Ces cas ont néanmoins été vérifiés avec les exemples artificiels. Les résultats détaillés sont enregistrés localement dans data/modelisation/verification_pretraitements.json, incluant noms, champs sources et diagnostics pour chaque combinaison.

Ces 20 combinaisons et leurs réajustements de contrôle concernent uniquement les prétraitements. Elles ne consomment aucun des 140 ajustements de classifieurs du budget de recherche. Le champ preprocessing_fits du JSON dénombre les 20 combinaisons principales, hors réajustements et exemples artificiels.

## Reproduction et suite

```sh
.venv/bin/python scripts/verifier_pretraitements.py
```

Le [notebook de phase 6](../notebooks/06_modelisation.ipynb) exécute cette commande et présente les résultats de contrôle. Le test réservé est exclu des ajustements. Les limites sémantiques des données et l’arbitrage métier sur les horaires restent ceux du protocole.

La tâche 3 intégrera ces pipelines au moteur de validation, appliquera les contraintes de ressources et implémentera les métriques et la référence. Les tests de la présente tâche vérifient les transformations. Ils ne constituent pas une mesure de performance prédictive.
