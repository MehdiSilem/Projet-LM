# Identifiants et répétitions · Phase 2, tâche 4

Contrôle reproductible avec Python standard depuis la racine du dépôt.

`python3 scripts/audit_identifiants.py`

Un autre dossier de sources peut être passé en argument. Les comparaisons de clés utilisent leur valeur entière. Les profils comparent les valeurs brutes, avec NA conservé comme modalité manquante.

## Clés et lignes complètes

| Table | Lignes | Clés distinctes valides | Clés invalides ou absentes | Clés répétées | Lignes supplémentaires pour ces clés | Lignes entièrement dupliquées |
|---|---:|---:|---:|---:|---:|---:|
| general_data.csv | 4410 | 4410 | 0 | 0 | 0 | 0 |
| manager_survey_data.csv | 4410 | 4410 | 0 | 0 | 0 | 0 |
| employee_survey_data.csv | 4410 | 4410 | 0 | 0 | 0 | 0 |
| in_time.csv | 4410 | 4410 | 0 | 0 | 0 | 0 |
| out_time.csv | 4410 | 4410 | 0 | 0 | 0 | 0 |

## Correspondance avec la table RH

| Table | Clés RH absentes | Clés supplémentaires |
|---|---:|---:|
| general_data.csv | 0 | 0 |
| manager_survey_data.csv | 0 | 0 |
| employee_survey_data.csv | 0 | 0 |
| in_time.csv | 0 | 0 |
| out_time.csv | 0 | 0 |

Conditions pour des jointures complètes un-à-un sur les cinq tables : satisfaites.

## Profils RH répétés

Un profil est défini par une liste explicite de colonnes. Son nombre dépend de cette liste. La cible et EmployeeID sont exclus des clés de profils.

| Clé de profil | Profils distincts | Groupes de plusieurs lignes | Lignes dans ces groupes | Copies au-delà de la première | Répartition taille de groupe → nombre de groupes |
|---|---:|---:|---:|---:|---|
| Toutes les 22 caractéristiques RH | 1498 | 1470 | 4382 | 2912 | {1: 28, 2: 28, 3: 1442} |
| 20 caractéristiques RH, hors NumCompaniesWorked et TotalWorkingYears | 1470 | 1470 | 4410 | 2940 | {3: 1470} |

La seconde clé ignore deux variables RH comportant des NA, pour mesurer si des différences de disponibilité masquent des profils autrement identiques. Ce regroupement conservateur peut réunir des salariés distincts partageant les mêmes caractéristiques.

## Implications proposées

- En phase 3, contrôler les clés à chaque jointure et vérifier que les effectifs restent identiques.
- Conserver les lignes par EmployeeID jusqu’à une décision documentée. La ressemblance des caractéristiques seule ne permet pas de conclure à une erreur de duplication.
- En phase 4, définir une règle de groupes à partir des caractéristiques avant de créer les partitions. Maintenir les copies potentielles dans une même partition limite le risque de surestimation des performances.
- Vérifier alors la sensibilité de l’évaluation au choix de la clé de profil. La clé conservatrice présentée ici constitue une proposition à examiner.

Les tableaux sont des résultats d’audit structurel. Les différences de satisfaction et d’horaires entre salariés feront l’objet des analyses prévues dans les phases suivantes.
