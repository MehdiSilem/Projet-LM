# Notebook de remise · Phase 9, tâche 2

Livraison du 2026-12-05 : [notebook de restitution](../notebooks/09_restitution.ipynb), organisé en douze sections avec sommaire. Il couvre besoin, sources et préparation, protocole, exploration, comparaison et amélioration, choix final, test, diagnostics, actions, éthique, reproduction et conclusion.

Les tableaux de population, du seuil et du test lisent les registres locaux ; les figures proviennent des analyses existantes. Les commentaires distinguent association, prédiction et efficacité d'intervention. La réserve historique du gel est visible dès l'introduction et dans la section du choix final : le notebook ne reprend pas les affirmations historiques non démontrées comme des faits certifiés.

## Exécution et vérification

Depuis la racine du projet, avec l'environnement et les données locales déjà disponibles :

```sh
.venv/bin/python scripts/verifier_notebook09.py
```

Le vérificateur utilise explicitement le Python courant pour un nouveau noyau, efface les sorties avant exécution puis contrôle huit cellules exécutées, absence d'erreur, liens locaux, ancres du sommaire et empreintes des artefacts finaux. Deux essais négatifs couvrent une cellule non exécutée et un lien absent. Le notebook enregistré contient les sorties agrégées et les figures intégrées ; aucune ligne salarié n'est affichée.

Une première exécution a révélé un libellé de partition incorrect (`developpement` au lieu du champ source `development`) ; il a été corrigé. Le lancement est désormais effectué par nbclient avec le Python du projet, sans dépendre du lanceur Jupyter global.

## Périmètre et limites

Le notebook restitue des résultats conservés et contrôle leurs registres. Il n'entraîne aucun modèle et ne recalcule pas les 660 inférences perturbées. Les rapports de phases donnent les méthodes et commandes de calcul ; les commandes historiques peuvent écrire des résultats ou exiger un état antérieur au test. La tâche 6 a vérifié la restitution depuis une copie isolée, sans reconstruire tous les calculs historiques. Une reproduction complète nécessiterait un espace distinct.

La lecture des sorties est possible sans les données individuelles. La réexécution exige les sources et registres locaux sous data, exclus du dépôt public ; aucune autonomie d'un clone public n'est revendiquée. Une installation dans un environnement virtuel neuf sur la même machine a été vérifiée en tâche 6, avec sorties identiques. Ce contrôle ne vaut pas validation sur une autre machine ou un autre système. Voir le [rapport de vérification](verification-restitution.md).

La [bibliographie annotée](bibliographie-annotee.md), les [notes orales](soutenance.md) et le [dossier de remise](../GUIDE_REMISE.md) sont livrés. Le porteur déclare une répétition de 20 minutes et a adopté les sept arbitrages dans le [compte rendu éthique](compte-rendu-ethique.md) ; une délibération collective n'est pas établie. La tâche 3 conserve cette réserve. Aucun envoi au jury ni publication effectué. Le support HTML livré se lit sans Python ; sa régénération utilise nbconvert, outil non inclus dans requirements.txt.
