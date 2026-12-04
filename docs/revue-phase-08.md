# Revue finale · Phase 8

Les sept tâches sont livrées avec les réserves explicites ci-dessous. La phase transforme les résultats en propositions de fidélisation évaluables et prépare le dossier éthique CESI.

| Tâche | Livrable | Contrôle de livraison |
|---|---|---|
| 1 · Preuves et méthodes | [Cadre](cadre-recommandations.md) | Sources, populations, permutations et conventions de petits effectifs définies |
| 2 · Explicabilité | [Rapport](explicabilite-modele.md) | 21 variables et un bloc, 30 permutations par groupes chacun ; agrégats, bijections et empreintes vérifiés |
| 3 · Disparités | [Audit](audit-disparites.md) | Matrices recalculées depuis les sources, populations, dénominateurs et divisions nulles contrôlés |
| 4 · Recommandations | [Fiches RH](recommandations-rh.md) | Quatre propositions reliées aux preuves, avec limites, rôles proposés et indicateurs |
| 5 · Évaluation des actions | [Pilotes](pilotes-rh.md) | Comparaison prospective, calendrier proposé, ressources à définir et critères de décision |
| 6 · Responsabilité | [Dossier éthique](ethique-responsabilite.md) | Sept exigences ALTAI, sources annotées, décisions et inconnues distinguées |
| 7 · Restitution | [Notebook](../notebooks/08_recommandations.ipynb) et [vérificateur](../scripts/verifier_phase08.py) | Exécution depuis un noyau vide, liens locaux, contrôles des registres et conservation des artefacts |

## Résultats et portée

L'expérience totale et les satisfactions contribuent au classement du modèle sur ce test. Les 660 permutations sont des diagnostics post-test ; leur dispersion ne constitue pas un intervalle de confiance. L'audit relève des disparités de détection par âge, genre et situation matrimoniale, sans établir de causalité ni démontrer l'équité du modèle.

Les quatre actions proposées concernent l'environnement, les déplacements, l'accompagnement et le contenu du poste. Elles ne sont pas déclenchées automatiquement par un score. Les pilotes définissent comment examiner leur efficacité ; aucune baisse des départs n'a été démontrée par une intervention réelle.

## Vérification et reproduction

Le notebook restitue les registres existants et les documents. Il ne recalcule pas les permutations et n'entraîne aucun modèle. Le contrôle final externe exige quatre cellules exécutées avec sorties ; son mode interne vérifie uniquement les contenus, sans certifier sa propre exécution. Le vérificateur rejette également un notebook dont une cellule est marquée non exécutée.

Les contrôles des phases précédentes vérifient les prédictions test, les matrices et les empreintes des données. Les agrégats d'explicabilité sont rapprochés des variations enregistrées ; cette revue ne reproduit pas les 660 inférences perturbées. Les vérifications de liens portent sur les fichiers locaux ; les sources officielles d'éthique ont été consultées en tâche 6.

```sh
.venv/bin/python scripts/verifier_phase08.py
```

Le bilan externe est conservé dans `data/recommandations/revue_phase08.json`. Les fichiers individuels, permutations et artefacts restent locaux, hors Git. Les tableaux du notebook sont agrégés.

## Renforcement après analyse critique

Les contrôles ont été renforcés après les essais négatifs de l'[analyse complémentaire](analyse-phase-08.md). Le contrôle des disparités exige les modalités attendues sans doublon, les quatre taux complets, la référence globale, les comptes dérivés, les écarts et le seuil du manifeste. Celui de l'explicabilité rapproche les noms et importances internes du pipeline gelé, vérifie les champs du bloc, les rangs, l'AP de référence, la graine et les permutations exactes. Il ne refait toujours pas les 660 inférences perturbées.

La commande `.venv/bin/python scripts/test_controles_phase08.py` couvre quatorze altérations en mémoire et la conversion des liens du notebook. Les liens locaux des sorties Markdown sont également vérifiés depuis le dossier notebooks après exécution. Les rapports portent une actualisation séparant leur état final des annonces historiques de tâches. Le tableau des disparités distingue l'effectif total suffisant de la fiabilité de chaque taux.

## Réserves maintenues

- La preuve autonome du gel historique avant test reste incomplète ; aucune reconstitution rétroactive n'est revendiquée.
- Les échanges réels de l'équipe et décisions métier restent à recueillir et attribuer. Le dossier éthique est préparatoire.
- Les pilotes, leurs moyens et leurs objectifs ne sont pas approuvés ni mis en œuvre. Leur efficacité reste inconnue.
- La consommation énergétique et les émissions ne sont pas mesurées. Les temps disponibles ne couvrent pas tout le projet.
- La reproduction sur une machine neuve et la publication Git restent à organiser.

Avis : la phase 8 est livrée dans son périmètre d'analyse et de propositions. La phase 9 devra finaliser le notebook de remise, le document éthique avec échanges effectivement tenus, la bibliographie annotée et la soutenance de 20 minutes. Aucun lancement de phase 9 n'est inclus dans cette livraison.
