# Phase 9 · Restitution et préparation de la soutenance

**Actualisation du 5 décembre 2026 :** le porteur du projet a explicitement adopté les sept arbitrages par la réponse « je les retiens ». Voir le [compte rendu](compte-rendu-ethique.md). Cette décision personnelle est confirmée ; une délibération collective n'est pas établie. Les mentions antérieures de propositions en attente décrivent l'état avant cette adoption.

Plan établi le 2026-12-05. Statut : tâches 1, 2 et 4 à 7 livrées, [dossier assemblé avec réserves](revue-phase-09.md). Tâche 3 partiellement réalisée : échanges éthiques réels non fournis. Durée orale déclarée de 20 minutes. Le porteur du projet gère les modalités et l'envoi ; aucun envoi ni push effectué ici.

## Objectif

Préparer une remise claire, vérifiable et défendable au regard de la [fiche de cadrage](fiche-cadrage.md) : notebook Jupyter à envoyer la veille, document éthique retraçant les échanges réels, bibliographie annotée et soutenance de 20 minutes intégrant le notebook.

La phase part des livrables existants, notamment de la [revue de phase 8](revue-phase-08.md). Elle ne lance pas une nouvelle recherche de modèle. Le modèle retenu, le seuil et les résultats test restent les références ; les diagnostics post-test sont présentés comme tels.

## Sept tâches successives

| Tâche | Travail prévu | Livrable et critère de fin |
|---|---|---|
| 1 · Contrôler la couverture des consignes | Rapprocher chaque exigence CESI des fichiers et preuves disponibles. Vérifier les chiffres de référence, inventorier les écarts et dépendances. Distinguer livrables obligatoires, améliorations facultatives et réserves impossibles à lever rétrospectivement. | Matrice exigence → preuve → emplacement dans la restitution → état → reste à faire. Liste des informations à recueillir, dont date de soutenance et échanges d'équipe. Aucun élément déclaré satisfait sans preuve. |
| 2 · Construire le notebook de remise | Produire un parcours unique : besoin, sources et temporalité, audit, préparation, profils répétés et partitions, exploration, référence, modèles, amélioration avec horaires, choix final et seuil, test, erreurs, explicabilité, recommandations et limites. Réutiliser les scripts et registres de référence ; expliquer les choix et les figures. | Notebook de remise lisible, avec sommaire, chiffres sourcés, graphiques commentés et liens fonctionnels. Distinguer explicitement restitution des résultats conservés et commandes permettant de reproduire les calculs. Aucun entraînement déclenché implicitement par la lecture. |
| 3 · Finaliser le document éthique | Consolider les sept axes, les décisions sur les horaires et variables personnelles, les disparités, la supervision, la confidentialité et la durabilité. Intégrer les échanges réellement tenus : date, participants, arguments, désaccords, décision et responsable. | Document éthique relié aux preuves et registre des décisions. Si les échanges réels ne sont pas disponibles, préparer les questions et signaler le livrable incomplet ; ne pas inventer ni antidater les délibérations. Les garanties d'un déploiement restent des propositions. |
| 4 · Consolider bibliographie et conditions de partage | Inventorier et vérifier les références effectivement utilisées, privilégier les sources primaires, annoter leur apport et les choix éclairés. Examiner attribution, licences des contenus repris et possibilités de redistribution des données. | Bibliographie annotée, références reliées aux passages concernés et tableau des conditions de partage. Les droits inconnus restent signalés ; aucune licence de données présumée. |
| 5 · Préparer la soutenance de 20 minutes | Construire le fil oral, les supports utiles et les passages à montrer dans le notebook. Préparer les réponses sur les profils répétés, les fuites, les métriques, le seuil, les horaires, l'équité, la causalité et les réserves historiques. | Déroulé minuté totalisant 20 minutes, notes orales, transitions et questions-réponses. Support de secours lisible sans exécution en direct. Une estimation de durée n'est pas présentée comme une répétition réelle. |
| 6 · Vérifier la reproduction et répéter la démonstration | Tester l'installation dans un environnement isolé à partir des dépendances documentées ; vérifier l'accès aux entrées locales et l'absence de chemins personnels requis. Exécuter le notebook depuis un noyau vide, contrôler liens, sorties, figures et concordance des chiffres. Répéter techniquement le parcours ; recueillir ensuite la durée réelle de l'oral de l'étudiant. | Rapport de vérification avec commandes, versions, périmètre, anomalies corrigées et limites. Un environnement isolé sur la même machine ne vaut pas test sur une machine neuve. Toute reproduction de calculs coûteux se fait dans un espace distinct et avec comparaison, sans écraser les résultats historiques ni retoucher les choix. |
| 7 · Assembler et auditer la remise | Rassembler les livrables, guide d'exécution et manifeste d'empreintes ; contrôler cohérence entre notebook, éthique, bibliographie et oral. Examiner les fichiers destinés au dépôt public, les sorties des notebooks et les pièces jointes pour éviter les données individuelles ou secrets. Actualiser README, plan et journal. | Dossier de remise identifié et checklist finale : exigences satisfaites, éléments manquants et réserves acceptées explicitement. Échéance de remise calculée lorsque la date de soutenance est connue. Préparer la publication et vérifier l'identité Git avant tout commit ; aucun envoi au jury ni push automatique dans cette tâche. |

## Proposition de répartition des 20 minutes

| Séquence | Durée |
|---|---:|
| Besoin métier, question et périmètre | 2 min |
| Données, audit et préparation | 3 min |
| Protocole, groupes et prévention des fuites | 3 min |
| Modèles, amélioration et choix final | 4 min |
| Test, erreurs et limites | 3 min |
| Recommandations, éthique et durabilité | 4 min |
| Conclusion et suites proposées | 1 min |

Les passages dans le notebook sont inclus dans ces durées. Le temps de questions du jury n'est pas présumé inclus dans les 20 minutes ; vérifier les modalités si une consigne complémentaire existe.

## Dépendances et réserves à conserver

- Recueillir la date et les modalités de soutenance/remise lorsqu'elles sont disponibles ; aucune échéance précise n'est inventée.
- Les échanges d'équipe et la répétition orale réelle nécessitent des contributions humaines. Avancer sur les travaux indépendants si ces éléments manquent, en conservant leur statut ouvert.
- La preuve historique du gel avant test ne peut pas être recréée par un nouveau manifeste. Les empreintes de remise attestent uniquement l'état à la livraison.
- Les données sont synthétiques ; les pilotes ne sont pas réalisés, leurs moyens ne sont pas validés et leur efficacité n'est pas connue. Leur lancement n'est pas une condition de fin du projet pédagogique.
- Aucune énergie ou émission n'a été mesurée ; conserver le bilan de ressources avec ses limites.
- Le dépôt public et la remise pédagogique peuvent avoir des contenus différents. Les données individuelles et artefacts locaux ne sont pas publiés par défaut. Toute publication conserve la contrainte d'identité : pas de commit au nom de « mac ».

## Critère de clôture

Les quatre livrables attendus doivent être présents et cohérents, la vérification reproductible documentée et les réserves visibles. Une tâche nécessitant des échanges réels ou une répétition humaine reste partiellement réalisée tant que la preuve manque. La préparation du dossier, son envoi effectif et une éventuelle publication Git sont des événements distincts à tracer.
