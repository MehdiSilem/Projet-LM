# Vérification de restitution · Phase 9, tâche 6

Contrôle du 2026-12-05. La restitution a été exécutée dans un environnement virtuel neuf, depuis une copie du projet placée dans un autre dossier de la même machine. Les huit sorties de cellules sont identiques à celles du notebook de référence. Aucun entraînement ni remplacement du modèle n'a été effectué.

## Installation et périmètre

La copie contient scripts, docs, notebooks, fichiers de pilotage et données locales. L'environnement .venv initial n'a pas été copié. Un nouvel environnement Python 3.15.2 a été créé sans accès aux paquets système ; les dépendances ont été installées depuis requirements.txt, avec utilisation du cache pip. La vérification a supprimé PYTHONPATH, désactivé les paquets utilisateur et limité PATH au nouvel environnement et aux outils système. Les répertoires de configuration Jupyter/IPython étaient propres à la copie. Le noyau utilise explicitement le Python de cet environnement.

La [preuve structurée](validation-phase09.json) conserve la plateforme, les résultats des contrôles et les empreintes des artefacts. La [liste résolue des dépendances](environnement-validation-phase09.txt) inclut les dépendances transitives de cette installation. Elle décrit l'environnement contrôlé, sans garantir son installation sur tous les systèmes.

## Résultats

| Contrôle | Résultat observé |
|---|---|
| Installation depuis requirements.txt | Réussie dans le nouvel environnement |
| pip check | Aucune dépendance incohérente |
| Notebook final depuis un noyau vide | Huit cellules exécutées sans erreur |
| Comparaison avec le notebook de référence | Sorties des huit cellules intégralement identiques, figures incluses |
| Modèle, manifeste et résultats test | Empreintes identiques avant/après, dans l'original et dans la copie |
| Tests des registres de phase 8 | Quatorze altérations simulées rejetées |
| Tests du notebook | Cellule non exécutée et lien absent rejetés |
| Recherche de chemins personnels dans scripts et notebook final | Aucun chemin /Users/, /opt/homebrew ou Downloads trouvé lors du contrôle |
| Support HTML de secours déplacé avec le projet | Quatre figures intégrées, aucun script, ancres et liens locaux valides |

## Parcours technique de démonstration

Le [déroulé](soutenance.md) utilise les sections 1, 2, 3, 4 à 6, 7, 8 à 10 et 12 du notebook. Le sommaire et les ancres sont contrôlés, les sorties nécessaires sont enregistrées : tableau des partitions, comparaison et gain des horaires, seuils, métriques test et matrice, importance et propositions. La démonstration peut se faire sans relancer les cellules.

Le [support HTML](../notebooks/09_restitution-secours.html) contient directement les tableaux, le texte et les quatre figures ; il ne charge ni script ni image distante. Les rapports liés restent accessibles si le dossier du projet accompagne ce fichier. Le contrôle porte sur la structure, les ressources et les sorties, pas sur une projection dans la salle réelle. Lisibilité à distance, zoom, équipement de la salle et connexion au vidéoprojecteur restent à vérifier avant la séance.

## Répétition orale déclarée

À la question concernant la répétition à voix haute, le porteur du projet a répondu « 20 min » le 2026-12-05. Cette durée déclarée correspond à la cible du déroulé. Elle n'a pas été observée ni chronométrée par l'agent. La date effective de la séance, les intervenants et les passages difficiles n'ont pas été précisés ; aucune absence de difficulté n'en est déduite.

## Refaire la vérification

Dans une copie locale du projet comprenant les données et registres de référence, créer un nouvel environnement sans copier .venv :

```sh
python3.15 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
PYTHONNOUSERSITE=1 .venv/bin/python scripts/verifier_notebook09.py
PYTHONNOUSERSITE=1 .venv/bin/python scripts/test_controles_phase08.py
```

Pour reproduire exactement la démarche d'isolation, retirer PYTHONPATH, limiter PATH au nouvel environnement et aux outils système, et attribuer des dossiers de configuration Jupyter/IPython dédiés à la copie. Le script écrit uniquement le notebook exécuté de cette copie ; il contrôle la conservation des artefacts finaux. La liste résolue fournit les versions observées si une dépendance transitive évolue.

## Limites maintenues

- Il s'agit d'une installation neuve sur la même machine, avec le même interpréteur de base ; aucun test sur un autre système ou une machine vierge n'est revendiqué.
- Les données et registres ont été copiés localement. Un clone public sans ces entrées ne peut pas réexécuter la restitution ; les droits de redistribution restent non établis.
- La validation porte sur la restitution et ses contrôles, pas sur une reconstruction complète depuis les CSV ni sur une répétition des 140 entraînements ou des 660 permutations. Les résultats historiques sont conservés.
- Le support HTML préexistant a été contrôlé. Sa régénération avait utilisé nbconvert disponible sur la machine ; nbconvert ne figure pas dans requirements.txt. La lecture du HTML livré n'en dépend pas.
- La preuve historique du gel, les échanges éthiques réels et les modalités de remise restent ouverts. La durée déclarée ne fournit ni preuve de délibération d'équipe ni validation de tous les livrables par le jury.

La tâche 6 est livrée dans ce périmètre. La tâche 7 devra assembler les fichiers et reprendre ces limites dans la checklist de remise.
