# Attribution et conditions de partage

Contrôle documentaire du 2026-12-05 — tâche 4. Ce document consigne les éléments connus et inconnus ; il ne remplace pas l'audit des fichiers de remise prévu en tâche 7 et ne constitue pas un avis juridique.

| Élément | Provenance / contrôle effectué | Traitement prévu et réserve |
|---|---|---|
| Sujet CESI, captures et supports pédagogiques | Référentiel local, contenu fourni par l'utilisateur | Citer le sujet et synthétiser les consignes ; aucune autorisation de republier intégralement les supports n'est établie |
| CSV et archive de pointages | Quatre pièces reçues, empreintes dans l'inventaire ; origine Kaggle mentionnée indirectement | Conserver hors dépôt public. Aucune licence de redistribution propre à ces copies n'a été identifiée ; ni caractère synthétique ni disponibilité en ligne ne sont traités comme autorisation |
| Tables préparées, scores et artefacts | Dérivés locaux du jeu de données | Rester sous data, exclu du suivi ordinaire. Ne pas supposer que la transformation lève les restrictions éventuelles sur les sources |
| Rapports et figures agrégées | Rapports du projet, figures produites par les scripts Matplotlib | Mentionner que les calculs portent sur les données pédagogiques reçues. Vérifier faibles effectifs et sorties lors de la remise ; la création d'une figure ne règle pas à elle seule les droits sur les données |
| Code et notebooks du projet | Fichiers présents dans le dépôt de travail, développement assisté par Codex | Aucun fichier LICENSE propre au projet identifié. Ne pas annoncer une licence libre choisie sans décision du titulaire ; ne pas appliquer automatiquement la licence d'une dépendance au code du projet |
| Documents web cités | Pages officielles consultées et référencées dans la bibliographie | Liens et synthèses rédigées pour le projet ; aucun graphique ou long passage externe ajouté à cette tâche. Une citation n'autorise pas une reproduction intégrale |
| Bibliothèques Python | Versions directes installées et notices relevées dans l'inventaire JSON | Installer par dépendances, ne pas embarquer .venv. Si des bibliothèques ou composants sont redistribués, examiner et conserver leurs notices applicables |

## Dépendances : portée du relevé

Les métadonnées de scikit-learn, joblib, ipykernel et threadpoolctl déclarent BSD-3-Clause ; celles de nbformat et nbclient comportent le texte BSD à trois clauses. NumPy déclare une expression composite incluant BSD-3-Clause, 0BSD, MIT, Zlib et CC0-1.0. SciPy et Matplotlib fournissent des textes et notices plus longs : ils ne sont pas réduits ici à une étiquette unique couvrant tous leurs composants.

Le [relevé machine](inventaire-licences.json) conserve versions, expressions déclarées, première ligne de métadonnée et empreintes des notices repérées dans les distributions installées. Il couvre les neuf dépendances directes de requirements.txt ; il n'est pas un inventaire exhaustif des dépendances transitives, composants embarqués, polices ou droits de documentation. Le [fichier COPYING officiel de scikit-learn](https://github.com/scikit-learn/scikit-learn/blob/main/COPYING) a également été consulté ; cette branche évolutive ne remplace pas la notice de la version installée.

## État Git observé et décisions restantes

Lors de ce contrôle, `git ls-files` ne liste que README.md. Les fichiers de travail existent localement mais cela ne démontre ni leur publication ni l'état distant de GitHub. `.gitignore` exclut notamment data, .venv, CSV et ZIP ; il ne protège pas contre un ajout forcé, une copie dans un autre fichier ou une publication de sorties individuelles.

Avant la publication : confirmer le contenu effectivement destiné au public, vérifier les fichiers ajoutés et les sorties des notebooks, décider de la licence du code si souhaité et obtenir une base explicite avant redistribution des données. La remise au jury et la publication sur GitHub sont distinctes ; vérifier les modalités pédagogiques de transmission des pièces si elles sont nécessaires. Aucun push, ajout de licence au projet ou transfert de données n'est effectué en tâche 4. Les commits futurs doivent respecter la contrainte de ne pas être attribués à « mac ».

La tâche 4 est livrée avec les droits non établis explicitement signalés ; elle ne déclare pas les données librement redistribuables. Ces inconnues restent à suivre en tâche 7, sans empêcher de préparer une restitution agrégée.
