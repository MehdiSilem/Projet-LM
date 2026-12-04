# Interprétation des résultats finaux · Phase 7, tâche 6

Analyse du 4 décembre 2026 à partir des registres figés. Aucun réentraînement, changement de seuil ou ajustement motivé par le test n’a été réalisé.

## Comparaison agrégée

| Indicateur | Développement hors pli | Test réservé | Lecture prudente |
|---|---:|---:|---|
| AP | 0.339057 | 0.428008 | Le classement est meilleur sur cette partition test ; ce n’est pas une preuve de généralisation future. |
| Précision | 0.381679 | 0.463415 | La proportion d’alertes correspondant à un départ augmente sur le test. |
| Rappel | 0.350877 | 0.404255 | Le test détecte 57 départs sur 141, mais en manque 84. |
| F1 | 0.365631 | 0.431818 | Comparaison descriptive au seuil choisi sur le développement. |
| Taux d’alertes | 0.148526 | 0.139456 | 14,0 % du test reçoit une alerte, contre 14,9 % du développement hors pli. |

![Comparaison développement/test](figures/phase-07/comparaison-developpement-test.png)

## Lecture des erreurs sur le test

La matrice est `[[675, 66], [84, 57]]`. Le pipeline produit **123 alertes**, dont **57 départs détectés** et **66 fausses alertes**. Il manque **84 départs**. La référence constante manque les 141 départs et ne déclenche aucune alerte.

La charge d’intervention potentielle est donc de 123 dossiers à examiner dans cette cohorte, sous réserve d’une validation humaine. Le jeu de données ne fournit ni coût d’un départ manqué, ni coût d’une fausse alerte, ni capacité RH ; aucune économie ou bénéfice ne peut être chiffré.

![Distribution des scores](figures/phase-07/distribution-scores-test.png)

## Diagnostics de transfert

Le prétraitement n’a observé aucune modalité catégorielle inconnue sur le test : `{"Department": 0, "EducationField": 0, "JobRole": 0, "BusinessTravel": 0, "Education": 0, "JobLevel": 0, "StockOptionLevel": 0, "JobInvolvement": 0, "PerformanceRating": 0, "EnvironmentSatisfaction": 0, "JobSatisfaction": 0, "WorkLifeBalance": 0}`. Aucun champ appris n’était entièrement vide. Ce contrôle indique une compatibilité de vocabulaire, pas une absence de dérive statistique.

Le modèle est une forêt aléatoire et ses scores n’ont pas été calibrés. Un score de 0,4 n’est donc pas une probabilité interprétable comme un risque individuel de 40 %. Le seuil 0,217258 a été réglé sur le développement et peut ne pas être optimal dans une nouvelle cohorte ; il reste toutefois inchangé pour préserver l’indépendance du test.

## Limites et recommandations

- Les salariés sont regroupés par profils répétés et la cohorte est synthétique ; la portée externe et l’incertitude ne se déduisent pas de cette seule partition.
- Le test est une évaluation indépendante de la sélection, mais il n’est pas une validation prospective. Une future cohorte temporelle ou externe serait nécessaire.
- Les variables et le seuil ne doivent pas être retouchés à partir de ces résultats. Une modification nécessiterait une nouvelle évaluation indépendante.
- Les alertes ne doivent pas être utilisées pour sanctionner ou automatiser une décision RH. Elles peuvent seulement soutenir une revue humaine, avec transparence, droit de contestation et analyse des biais à compléter.
- L’usage des horaires reste exclu de la décision actuelle faute d’arbitrage éthique documenté ; le gain technique observé précédemment ne suffit pas à autoriser cette variable.

## Reproduction

```sh
.venv/bin/python scripts/interpreter_resultats_finaux.py
.venv/bin/python scripts/verifier_test_final.py
```

La tâche 7 vérifiera la cohérence finale des artefacts, des empreintes, de la chronologie et de la restitution.
