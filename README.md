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
  <img src="https://img.shields.io/badge/Status-In%20progress-F59E0B?style=for-the-badge" alt="Status">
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

### Pipeline prévu

1. Importer les fichiers et documenter leur structure.
2. Vérifier les identifiants, les doublons, les valeurs manquantes et les distributions.
3. Étudier la répartition de la cible <code>Attrition</code>.
4. Analyser les relations entre l’attrition et les variables explicatives.
5. Encoder les variables catégorielles et préparer les variables numériques.
6. Séparer les données d’entraînement et de test en conservant la proportion des classes.
7. Tester plusieurs approches, notamment la régression logistique, les arbres et les ensembles d’arbres.
8. Comparer les modèles avec la matrice de confusion, la précision, le rappel, le score F1 et l’AUC-ROC.
9. Interpréter les variables importantes et relier les résultats aux décisions RH.
10. Documenter les limites et les conditions d’utilisation du modèle.

Le **rappel de la classe <code>Attrition = Yes</code>** sera suivi avec attention. Un modèle qui détecte correctement les employés à risque peut être utile pour déclencher un accompagnement préventif, mais ses prédictions doivent rester une aide à l’analyse.

## Installation

~~~bash
git clone https://github.com/MehdiSilem/Projet-LM.git
cd Projet-LM
~~~

Placez ensuite les fichiers de données dans le répertoire prévu par les notebooks ou les scripts d’analyse.

> Les dépendances, les notebooks et les commandes d’exécution seront documentés au fur et à mesure de l’avancement du projet.

## Structure du dépôt

~~~text
Projet-LM/
├── README.md
├── data/           # Données locales, non versionnées
├── notebooks/      # Analyses exploratoires et modèles
├── src/            # Fonctions réutilisables
├── reports/        # Graphiques et résultats
└── requirements.txt
~~~

Cette structure décrit l’organisation cible du projet. Les dossiers seront ajoutés avec les livrables correspondants.

## Éthique et limites

Les variables RH peuvent révéler des informations sensibles sur les employés. Le modèle devra être évalué avec une attention particulière portée à l’équité entre les groupes, à l’interprétabilité des résultats et au risque de décisions automatisées injustes.

Les prédictions ne doivent pas servir à sanctionner ou écarter automatiquement un employé. Elles doivent soutenir une analyse humaine, contextualisée et respectueuse de la confidentialité.

Les données historiques ne garantissent pas que les mêmes relations resteront valables dans le temps. Les résultats devront donc être interprétés avec leurs limites statistiques et métier.

## Livrables attendus

- Analyse exploratoire des données.
- Jeu de données préparé et documenté.
- Comparaison de modèles de classification.
- Évaluation et interprétation du modèle retenu.
- Recommandations de fidélisation fondées sur les résultats.
- Présentation claire des choix, limites, enjeux éthiques et perspectives.

## Statut

**En cours de développement.** Le dépôt contient actuellement la documentation du projet. Les analyses, modèles et résultats seront ajoutés progressivement.

## Cadre pédagogique

Projet réalisé dans le cadre du bloc **Intelligence artificielle – Machine Learning** du cursus CESI. Il mobilise l’analyse de données, la classification supervisée, l’évaluation de modèles et la présentation de résultats devant un jury.

<div align="center">

---

Fait avec Python · Data Science · Machine Learning

</div>
