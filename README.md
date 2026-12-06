<div align="center">

# Projet-LM

### Prédire l’attrition des employés grâce au Machine Learning

<p>
  <strong>HumanForYou · CESI · Intelligence artificielle</strong>
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Machine%20Learning-Classification-7B61FF?style=for-the-badge" alt="Machine Learning">
  <img src="https://img.shields.io/badge/Domain-RH%20Analytics-0F766E?style=for-the-badge" alt="RH Analytics">
  <img src="https://img.shields.io/badge/Status-Prepared%20with%20reservations-F59E0B?style=for-the-badge" alt="Status">
</p>

<p>
  <a href="#-à-propos">À propos</a> ·
  <a href="#-données">Données</a> ·
  <a href="#-méthodologie">Méthodologie</a> ·
  <a href="#-installation">Installation</a> ·
  <a href="#-éthique-et-limites">Éthique</a>
</p>

</div>

<br>

## À propos

HumanForYou est une entreprise pharmaceutique fictive basée en Inde. Avec environ 4 000 employés et un taux de rotation annuel proche de 15 %, la direction souhaite mieux comprendre les facteurs associés aux départs et anticiper les situations à risque.

Ce projet analyse les données RH disponibles et construit un modèle de **classification supervisée** capable d’estimer la probabilité d’attrition d’un employé. Les résultats doivent aider à orienter les actions de fidélisation, tout en restant interprétables et responsables.

> **Question métier**
>
> Quels facteurs sont les plus liés au départ des employés et comment utiliser ces informations pour améliorer la rétention chez HumanForYou ?

## Objectifs

- Comprendre les facteurs associés à l’attrition des employés.
- Contrôler et préparer les données pour l’analyse.
- Fusionner les sources à partir de <code>EmployeeID</code>.
- Comparer plusieurs modèles de classification.
- Évaluer les performances avec des métriques adaptées au déséquilibre des classes.
- Interpréter les résultats et formuler des actions RH concrètes.
- Présenter les limites, les biais possibles et les enjeux éthiques.

## Données

Les quatre sources sont reliées par <code>EmployeeID</code>.

| Fichier | Contenu | Rôle |
| --- | --- | --- |
| <code>general_data.csv</code> | Profil personnel, poste, rémunération, ancienneté et variable <code>Attrition</code> | Table principale et cible |
| <code>manager_survey_data.csv</code> | Implication et évaluation de la performance par le manager | Variables liées au management |
| <code>employee_survey_data.csv</code> | Satisfaction de l’environnement, du poste et de l’équilibre de vie | Variables liées à l’expérience employé |
| <code>in_out_time.zip</code> | <code>in_time.csv</code> et <code>out_time.csv</code> sur l’année 2015 | Présence et durée de travail |

### Repères sur le jeu principal

| Indicateur | Valeur |
| --- | ---: |
| Employés | **4 410** |
| Départs (<code>Attrition = Yes</code>) | **711** |
| Employés restés (<code>Attrition = No</code>) | **3 699** |
| Variables de <code>general_data.csv</code> | **24** |
| Période des pointages | **2015** |

Les données couvrent notamment l’âge, le salaire, le rôle, le département, les déplacements, la distance domicile-travail, l’ancienneté, la satisfaction, l’implication et les horaires de présence.

## Méthodologie

~~~mermaid
flowchart LR
    A[Sources RH] --> B[Contrôle qualité]
    B --> C[Fusion EmployeeID]
    C --> D[Analyse exploratoire]
    D --> E[Préparation des variables]
    E --> F[Entraînement des modèles]
    F --> G[Évaluation]
    G --> H[Interprétation et recommandations RH]
~~~

### Démarche réalisée

Les quatre sources CESI ont été auditées puis rapprochées par `EmployeeID`. Les profils répétés ont été regroupés pour séparer développement et test. Sur cinq plis du développement, une référence constante, des régressions logistiques et des forêts aléatoires ont été comparées avec et sans horaires. La forêt sans horaires a été retenue. Le seuil a été choisi sur les prédictions du développement, puis le modèle a été évalué sur le test réservé.

Sur 882 salariés du test, le modèle produit 123 alertes, détecte 57 des 141 départs, en manque 84 et génère 66 fausses alertes. Quatre actions RH sont proposées, avec un pilote détaillé sur la prévisibilité des déplacements. Les résultats proviennent de données synthétiques.

## Lecture et environnement

Le [guide de remise](GUIDE_REMISE.md) indique l'ordre de lecture et les conditions de réexécution. Le [notebook de restitution](notebooks/09_restitution.ipynb) contient les résultats agrégés enregistrés ; [sa version HTML](notebooks/09_restitution-secours.html) permet une lecture sans noyau Python. Les dépendances directes sont dans [requirements.txt](requirements.txt). Une réexécution des calculs exige les sources et registres locaux du dossier `data/`, exclu du dépôt.

## Structure du dépôt

- `data/` — sources et registres locaux exclus du dépôt
- `notebooks/` — analyses des phases et restitution finale
- `scripts/` — préparation, modélisation et contrôles
- `docs/` — rapports, figures, éthique, bibliographie et oral
- `livraison/` — archive de remise locale exclue du dépôt

## Éthique et limites

Les variables RH peuvent révéler des informations sensibles sur les employés. Le modèle devra être évalué avec une attention particulière portée à l’équité entre les groupes, à l’interprétabilité des résultats et au risque de décisions automatisées injustes.

Les prédictions ne doivent pas servir à sanctionner ou écarter automatiquement un employé. Elles doivent soutenir une analyse humaine, contextualisée et respectueuse de la confidentialité.

Les données historiques ne garantissent pas que les mêmes relations resteront valables dans le temps. Les résultats devront donc être interprétés avec leurs limites statistiques et métier.

## Livrables préparés

Le dossier comprend le notebook de restitution, le document éthique, une bibliographie annotée et un déroulé oral de 20 minutes. Le [protocole de pilotes](docs/pilotes-rh.md) décrit comment évaluer les propositions RH. L'archive locale est préparée avec les réserves indiquées dans le [guide](GUIDE_REMISE.md). L'envoi au jury relève des modalités communiquées par le CESI.

## Cadre pédagogique

Projet réalisé dans le cadre du bloc **Intelligence artificielle – Machine Learning** du cursus CESI. Il mobilise l’analyse de données, la classification supervisée, l’évaluation de modèles et la présentation de résultats devant un jury.

<div align="center">

---

Fait avec Python · Data Science · Machine Learning

</div>
