# HumanForYou · Fiche de cadrage

## 1. Besoin métier

HumanForYou, entreprise pharmaceutique implantée en Inde, emploie environ 4 000 personnes et connaît un taux de rotation annuel d’environ 15 %. Lorsqu’un salarié quitte un projet, l’équipe risque de prendre du retard sur ses engagements auprès des clients et des partenaires. Les RH doivent recruter un remplaçant, puis l’équipe doit le former avant qu’il puisse reprendre pleinement les missions du poste.

**Décision à éclairer** — Quelles actions de fidélisation la direction et les RH devraient-elles expérimenter en priorité ? Pour guider ce choix, elles ont besoin d’identifier les conditions de travail associées aux départs sur lesquelles l’entreprise peut agir.

*Source : CESI, bloc Intelligence artificielle (Machine Learning), rubrique Projet, « IA for HumanForYou ». Les ordres de grandeur cités proviennent de l’énoncé.*

## 2. Problématique proposée

Dans quelle mesure les données disponibles fin 2015 permettent-elles d’anticiper les départs de salariés en 2016, et quelles actions de fidélisation HumanForYou pourrait-elle tester en priorité au regard des facteurs associés à ces départs ?

Cette formulation appelle deux résultats : une mesure de la capacité prédictive du modèle et des propositions d’action reliées aux observations. L’efficacité des mesures de fidélisation restera à évaluer sur le terrain.

## 3. Périmètre de l’étude

L’étude porte sur les salariés de HumanForYou représentés dans les données synthétiques de 2015. L’unité d’analyse est **un salarié**, identifié par `EmployeeID` dans les différentes sources. La prédiction se place au **31 décembre 2015** et utilise uniquement les informations disponibles à cette date. La cible `Attrition` indique si le salarié a quitté l’entreprise au cours de **2016** (`Yes` ou `No`).

| Source fournie | Apport à l’étude |
|---|---|
| `general_data.csv` | Décrit le poste, la rémunération, l’ancienneté et les déplacements. La colonne cible sert à connaître l’issue observée en 2016 et reste séparée des prédicteurs. |
| `manager_survey_data.csv` | Apporte le regard du manager sur l’implication et la performance en février 2015. |
| `employee_survey_data.csv` | Apporte le point de vue du salarié sur son poste, son environnement et son équilibre de vie en juin 2015. L’enquête est facultative ; `NA` désigne une question restée sans réponse. |
| `in_out_time.zip` | Les entrées et sorties de janvier à décembre 2015 permettent d’estimer l’amplitude de présence entre deux pointages d’une même journée. Cette amplitude peut inclure des pauses. |

**Portée des conclusions.** Une association entre déplacements fréquents et départs, par exemple, justifierait d’étudier l’organisation des déplacements. L’effet d’un changement sur la fidélisation devrait être évalué séparément.

## 4. Critères de réussite

| Question à trancher | Preuve attendue |
|---|---|
| Le modèle apporte-t-il une information utile sur les départs ? | Comparer les modèles sur les mêmes partitions à une référence simple qui prévoit le maintien de tous les salariés. Rapporter le gain ou l’absence de gain en précision moyenne (AP) pour la classe « départ ». Pour une référence qui attribue le même score à tous, l’AP correspond à la proportion de départs. |
| Que représentent les erreurs pour les RH ? | Sur le test réservé, compter les départs détectés, les départs manqués et les fausses alertes. Présenter le rappel (part des départs détectés) et la précision (part des alertes correspondant à un départ). En phase 7, choisir le seuil sur la validation en justifiant le compromis entre départs manqués et volume d’alertes, puis le fixer avant le test. |
| Chaque recommandation peut-elle être défendue et évaluée ? | Relier chaque action proposée à une observation chiffrée et vérifiable dans le notebook, préciser la limite de cette observation et nommer un indicateur qui permettra d’évaluer l’action sur le terrain. |

## 5. Attentes du CESI

Liste de contrôle pour la remise, établie d’après la rubrique « Projet → Livrables attendus » du sujet CESI.

- [ ] **Notebook Jupyter, à envoyer la veille de la soutenance.** Montrer comment le jeu d’analyse est construit, justifier les traitements et les algorithmes essayés, puis comparer leurs résultats avec des métriques interprétées. Documenter une tentative d’amélioration et justifier le modèle final au regard du besoin de HumanForYou.
- [ ] **Soutenance de 20 minutes intégrant le notebook.** Présenter les étapes précédentes, défendre les arbitrages et relier les propositions finales aux résultats. Expliquer au jury les limites des recommandations ainsi que les choix d’éthique et de durabilité.
- [ ] **Document éthique.** Retracer les échanges réels de l’équipe, les décisions motivées et les contrôles à prévoir, depuis la préparation des données jusqu’aux propositions au client. Les sept exigences du cadre ALTAI proposé par le CESI peuvent guider la réflexion.
- [ ] **Bibliographie annotée.** Pour chaque référence académique ou technique utilisée, indiquer son apport et la décision qu’elle a éclairée. Vérifier les droits d’auteur et les licences des contenus repris.

**Première question à discuter en équipe** — Quel gain par rapport à un modèle sans pointages justifierait l’usage des horaires de présence, compte tenu du risque de surveillance individuelle ? Consigner dans le journal les arguments, les garanties envisagées et la décision lorsque l’équipe aura délibéré.
