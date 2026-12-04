# Analyse critique de la phase 8

Date : 2026-12-04. Analyse complémentaire après livraison de la tâche 7, à la demande du porteur du projet. Aucun modèle réentraîné, aucune donnée ou prédiction modifiée, aucune phase 9 lancée.

Actualisation après demande de renforcement : les faiblesses des vérificateurs et des liens décrites ci-dessous ont été traitées ; quatorze cas d'altération sont désormais couverts par des tests de non-régression. Les statuts historiques sont signalés et la présentation des petits effectifs précisée. Voir la [revue actualisée](revue-phase-08.md). Le diagnostic initial est conservé pour la traçabilité ; les réserves métier et historiques restent ouvertes.

## Avis

La phase couvre les sept tâches du plan et répond au volet recommandations du cadrage : chaque action est reliée à une observation, une limite et des indicateurs. L'explicabilité et l'audit sont descriptifs, les pilotes prospectifs et le dossier éthique préparatoire. La remise finale n'est pas encore entièrement prête : contrôles à renforcer, présentation à harmoniser et échanges réels d'équipe à consigner.

## Acquis

- Explicabilité : 21 variables et un bloc d'expérience, 30 permutations par groupes chacun ; valeurs négatives, corrélations et limites post-test conservées. Aucune interprétation causale des importances.
- Disparités : trois dimensions, matrices et dénominateurs explicites, divisions nulles et petits effectifs signalés. Aucun verdict d'équité générale.
- Recommandations : quatre fiches hiérarchisées avec preuves, hypothèses, rôles proposés, populations, indicateurs et risques. L'accès au soutien ne dépend pas exclusivement d'une alerte.
- Pilotes : comparaison prospective par équipes, calendrier proposé, suivi des non-réponses et ressources, règles d'arrêt. Aucun effet de fidélisation inventé ; taille et moyens restent à définir avant une mise en œuvre réelle.
- Éthique : sept axes, distinction entre décisions documentées et gouvernance proposée, bilan de calcul avec périmètre et absence de mesure énergétique explicites.
- Livraison : notebook de restitution comportant quatre cellules exécutées et contrôle externe ; empreintes des artefacts finaux inchangées.

## Contrôles effectués pour cette analyse

La commande `scripts/verifier_phase08.py` réussit sur les fichiers actuels. Les contrôles portent sur 882 prédictions test, 22 analyses d'explicabilité et trois dimensions de disparités. Une vérification complémentaire confirme dans le registre actuel la référence globale, la présence des quatre taux, les comptes dérivés et les écarts en points.

Trois essais négatifs, réalisés en mémoire en substituant uniquement le contenu lu par le vérificateur, ont pourtant été acceptés à tort :

| Essai | Faiblesse confirmée | Renforcement attendu |
|---|---|---|
| Remplacer un écart de rappel au global par 999 points | `verifier_disparites.py` ne contrôle pas les écarts enregistrés | Recalculer référence globale, écarts et comptes dérivés |
| Supprimer tous les taux d'un sous-groupe | La boucle accepte un dictionnaire de taux vide | Exiger exactement les quatre taux et les modalités attendues |
| Remplacer un nom de variable par CHAMP_INEXISTANT | `verifier_explicabilite.py` contrôle le nombre de variables mais pas leur identité | Rapprocher noms, champs du bloc et rangs du pipeline et de la méthode prévue |

Ces essais ne prouvent pas que les résultats actuels sont faux. Ils montrent que la réussite des contrôles ne garantit pas l'exhaustivité ni toute la cohérence sémantique des registres. Les fichiers sources n'ont pas été altérés.

## Autres limites de livraison

- Le notebook affiche les rapports et les résultats enregistrés ; il ne reproduit pas les 660 inférences perturbées. Son exécution ne démontre donc pas une reproduction complète des calculs de phase 8.
- Les liens relatifs des documents sont repris tels quels dans les sorties Markdown du notebook. Leur base devient celle du notebook : par exemple `consolidation-exploration.md` n'est pas dans `notebooks/`. Le contrôle des liens depuis `docs/` ne couvre pas ce cas. Adapter les liens pour la restitution.
- Certains rapports conservent une formulation de fin de tâche devenue obsolète : l'audit annonce que la tâche 4 n'a pas commencé ; les fiches RH, pilotes et dossier éthique annoncent encore des tâches désormais réalisées. Conserver l'historique en le datant ou ajouter un état actuel explicite.
- Le qualificatif « interprétable » dépend de l'effectif total du sous-groupe, pas du nombre d'événements de chaque taux. Pour les 50 ans et plus, le rappel repose sur six départs seulement ; les avertissements sont présents, mais une formulation plus précise éviterait une lecture trop affirmative par le jury.
- Le document éthique exigé par le cadrage doit retracer de vrais échanges d'équipe. Le dossier actuel indique honnêtement qu'ils restent à recueillir ; cette exigence n'est pas encore satisfaite intégralement.

## Suite recommandée

Renforcer les vérificateurs avec ces cas négatifs, harmoniser les statuts et liens, puis préparer la restitution de phase 9. Réserver les accords métier, budgets et dimensionnement des pilotes à leur validation réelle. Maintenir explicitement la réserve historique du gel, les limites des données synthétiques et l'absence de mesure énergétique. Cette analyse ne lance pas les corrections ni la phase suivante.
