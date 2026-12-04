# Phase 8 · Recommandations, explicabilité et responsabilité

Actualisation : sept tâches terminées, avec les réserves de la [revue finale](revue-phase-08.md). Les [recommandations](recommandations-rh.md), [pilotes proposés](pilotes-rh.md), [dossier éthique préparatoire](ethique-responsabilite.md) et [notebook exécuté](../notebooks/08_recommandations.ipynb) sont livrés. Les échanges réels d'équipe et accords métier restent à recueillir. Aucun pilote lancé.

Le [cadre des recommandations](cadre-recommandations.md) fixe les méthodes et le [rapport d'explicabilité](explicabilite-modele.md) présente les 21 variables et le bloc expérience, avec 30 permutations par groupes. Cette phase transforme les résultats des phases 5 à 7 en propositions de fidélisation évaluables et prépare les éléments éthiques de la restitution CESI.

## Objectif

Répondre à la décision métier : quelles actions HumanForYou pourrait-elle expérimenter, sur quelles observations s'appuyer et comment mesurer leur effet ? Les résultats du modèle et les associations descriptives servent de preuves distinctes. Une importance prédictive ne démontre ni causalité ni efficacité d'une intervention.

## Tâches successives

| Tâche | Travail | Livrable et critère de fin |
|---|---|---|
| 1 · Consolider les preuves et fixer la méthode | Inventorier observations, résultats, réserves et sources. Définir les analyses d'explicabilité et de biais avant leur exécution : populations, variables, métriques, regroupements et règles de petits effectifs. | Matrice exigence → preuve → limite → analyse prévue. Méthode écrite et sources existantes référencées. |
| 2 · Expliquer les facteurs prédictifs | Examiner le pipeline gelé et rapprocher ses facteurs des constats exploratoires. Documenter les biais des importances des arbres ; compléter si nécessaire par une permutation descriptive avec graine, répétitions et agrégation par variable source fixées en tâche 1. Discuter les variables corrélées et la stabilité. | Rapport et figures agrégées distinguant association, importance prédictive et causalité. Aucun classement transformé directement en prescription RH. |
| 3 · Examiner les biais et les erreurs par groupe | Sur les prédictions déjà enregistrées, examiner âge, genre et situation matrimoniale à des fins d'audit uniquement. Présenter effectifs, départs, alertes, précision, rappel et faux positifs avec dénominateurs. Signaler les groupes trop petits et les observations dépendantes. | Audit descriptif des disparités, limites et contrôles futurs. L'absence de variable personnelle dans le modèle n'est pas assimilée à une absence de biais. |
| 4 · Formuler et prioriser les recommandations RH | Construire des propositions à partir des déplacements, de la satisfaction et de l'ancienneté si les preuves les soutiennent. Pour chacune : observation exacte, hypothèse, action proposée, population, responsable proposé, faisabilité, risque et limite. | Fiches d'actions hiérarchisées avec justification explicite. Aucun gain de fidélisation ou retour financier inventé. |
| 5 · Définir l'évaluation des actions | Décrire un pilote prospectif : comparaison pertinente, référence initiale, durée proposée et justification, indicateurs, collecte, critères d'arrêt et décision. Identifier les contraintes et valeurs que les RH devront fournir. | Protocole d'évaluation par action ; distinction entre efficacité de l'action et performance du modèle. Coûts, capacité RH et objectifs inconnus explicitement laissés à définir. |
| 6 · Documenter éthique, confidentialité et durabilité | Préparer une grille fondée sur les sept exigences ALTAI, avec sources officielles vérifiées lors de cette tâche. Examiner supervision humaine, surveillance par pointages, accès, conservation, transparence, contestation, équité et sobriété des calculs. Séparer propositions, décisions actées et échanges à tenir. | Dossier éthique préparatoire, registre des décisions et des questions ouvertes, bilan de ressources avec périmètre et limites. Pas de débat d'équipe ni d'accord métier fictif. |
| 7 · Vérifier et livrer la phase | Contrôler calculs, sources, figures et liens entre recommandations et preuves. Exécuter le notebook de restitution de phase dans un noyau vide, vérifier la conservation des empreintes du modèle et des résultats, rédiger la revue et actualiser README/journal. | Notebook de phase 8, rapport de recommandations, dossier éthique préparatoire et revue. Liste précise des éléments à finaliser en phase 9. |

## Règles d'analyse

Le modèle, son seuil et les résultats de phase 7 restent les références de l'évaluation initiale. Les diagnostics post-test sont identifiés comme tels. Ils ne servent pas à retoucher cette évaluation ; une amélioration future nécessiterait de nouvelles données indépendantes.

Les données individuelles restent locales. Les documents partagés utilisent des résultats agrégés. Les groupes de profils répétés doivent être pris en compte dans l'interprétation de toute dispersion ; aucun intervalle naïf supposant tous les salariés indépendants ne sera ajouté.

Le scénario retenu reste sans horaires. Leur intérêt exploratoire et leur gain technique ne constituent pas une autorisation d'usage individuel. Les recommandations de fidélisation et la politique d'utilisation des alertes sont documentées séparément.

La réserve de traçabilité historique de phase 7 reste visible. Aucun document de phase 8 ne prétendra reconstituer les preuves manquantes du gel avant test.

## Fin de phase et passage à la restitution

Chaque recommandation doit renvoyer à une observation vérifiable, une limite et un indicateur d'évaluation. Les analyses de biais et les propositions de gouvernance doivent être compréhensibles pour le jury. La phase 9 finalisera le document éthique, la bibliographie annotée, le notebook de remise et la soutenance de 20 minutes.

Les sept tâches ont été lancées successivement à la demande du porteur du projet. La phase 9 attend une nouvelle demande.
