# Phase 2 · Plan d’audit des données

**État — Audit réalisé, en attente de validation des traitements.** Les sept tâches sont documentées. La [synthèse](synthese-audit.md) rassemble les résultats et les décisions proposées pour la phase 3. Le [notebook](../notebooks/02_audit.ipynb) regroupe l’exécution des contrôles.

## Tâches à suivre dans l’ordre

| Tâche | Travail prévu | Preuve attendue |
|---|---|---|
| 1 · Inventorier et identifier les sources | Localiser les trois CSV et le ZIP fournis. Relever noms, tailles et empreintes SHA-256. Vérifier le contenu et l’intégrité du ZIP. Définir leur emplacement local et leur provenance CESI. | Inventaire permettant de retrouver les versions effectivement auditées. |
| 2 · Vérifier la lecture et les structures | Contrôler encodage, séparateur, en-têtes, nombres de lignes et colonnes, types observés et marqueurs de données manquantes. Identifier la clé dans chaque table, y compris la première colonne des pointages. | Tableau de structure des cinq tables et lecture reproductible avec erreurs explicites. |
| 3 · Construire le dictionnaire des variables | Relier chaque colonne à sa définition dans l’énoncé, son unité, son échelle ou ses modalités, sa période et son rôle potentiel. Signaler les écarts entre le nom du fichier et le libellé pédagogique. | Dictionnaire documenté ; les unités ou définitions incertaines sont indiquées avec la vérification à effectuer. |
| 4 · Contrôler identifiants et répétitions | Compter les identifiants absents ou répétés et comparer leurs ensembles entre sources. Distinguer lignes entièrement dupliquées et caractéristiques identiques sous des identifiants différents. Examiner les répétitions de profils sur les variables explicatives, en précisant la clé employée. | Bilan de correspondance des sources et des profils répétés, avec implications pour les jointures et la future séparation des données. |
| 5 · Auditer la qualité des données RH et des enquêtes | Compter les non-réponses par variable. Contrôler types, catégories autorisées, bornes, constantes et incohérences d’ancienneté ou d’expérience. Vérifier le codage et les valeurs manquantes de la cible. | Tableau des anomalies avec effectif, règle, conséquence possible et traitement proposé. |
| 6 · Auditer les pointages | Comparer dates et salariés des deux tables. Contrôler dates uniques, formats, concordance entre date du pointage et date de colonne, entrées-sorties manquantes ou isolées, durées négatives et amplitudes inhabituelles. | Bilan des paires exploitables et des cas à examiner, avec règles proposées pour les futurs agrégats. |
| 7 · Synthétiser et préparer les décisions | Rassembler les contrôles, expliquer les limites des sources synthétiques et proposer le traitement de chaque anomalie. Relever les implications éthiques des non-réponses et de l’usage des horaires. | Rapport d’audit et liste des décisions à valider avant la phase 3. |

## Livrables prévus

- Un inventaire des fichiers et de leur provenance.
- Un dictionnaire des variables, avec les définitions du sujet CESI.
- Un notebook d’audit exécutable et ses résultats de contrôle.
- Un rapport rassemblant les anomalies et les traitements proposés.
- Des entrées datées dans le journal pour les travaux et décisions.

La phase 3 appliquera les traitements retenus et construira la table d’analyse. La phase 4 fixera les partitions d’évaluation. Les comparaisons entre caractéristiques et départs seront menées en phase 5 sur l’entraînement.

## Conditions de fin de phase

- Chaque source est identifiée, lisible et décrite.
- Chaque colonne a une définition ou une question explicitement ouverte.
- La correspondance des identifiants et les répétitions sont quantifiées.
- Les données manquantes, incohérences et limites des pointages sont mesurées.
- Chaque anomalie relevée est accompagnée d’une proposition justifiée.
- Les choix à appliquer en phase 3 sont soumis au porteur du projet et sa décision est consignée.
