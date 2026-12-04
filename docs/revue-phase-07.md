# Revue finale · Phase 7

## Réserve issue de la revue critique

La chronologie historique n’est pas démontrée par les fichiers seuls : aucun horodatage immuable du gel ni instantané du code et des versions n’a été conservé avant le test. Le manifeste a été modifié après évaluation. Les compteurs et déclarations d’absence d’adaptation sont déclaratifs. Aucun historique manquant ne peut être recréé rétroactivement. La livraison conserve cette réserve et les résultats numériques existants.

Les contrôles renforcés rapprochent maintenant les identifiants, groupes et cibles des sources vérifiées. La validation externe du notebook exige sept cellules exécutées avec sorties ; son contrôle interne ne certifie pas sa propre exécution.

Revue du 4 décembre 2026. Les sept tâches de l’évaluation finale sont livrées. L’audit final relit les sorties enregistrées et n’ajuste ni le modèle, ni le seuil, ni les résultats du test.

## Livrables contrôlés

| Tâche | Preuve | Résultat |
|---|---|---|
| 1 · Cadre sécurisé | [Cadre](cadre-evaluation-finale.md) | 28 essais complets, prédictions hors pli couvertes, écritures atomiques et réserve test contrôlée. |
| 2 · Modèle admissible | [Sélection](selection-modele-final.md) | Forêt sans horaires retenue ; arbitrage horaires non autorisé faute de décision éthique documentée. |
| 3 · Seuil | [Choix du seuil](choix-seuil-final.md) | Seuil 0,217258 choisi par F1 sur le développement, vérification indépendante. |
| 4 · Pipeline final | [Pipeline gelé](pipeline-final-gele.md) | Un seul ajustement sur le développement, manifeste et empreinte de l’artefact, rechargement identique. |
| 5 · Test réservé | [Évaluation test](evaluation-test-final.md) | 882 prédictions, première évaluation après gel, référence constante comparée. |
| 6 · Interprétation | [Interprétation](interpretation-resultats-finaux.md) | Erreurs, charge de 123 alertes, calibration, généralisation et limites RH documentées. |
| 7 · Livraison | Ce document et [audit](../scripts/verifier_phase07.py) | Métriques recalculées, empreintes, couverture, chronologie, figures et notebook contrôlés. |

## Résultat final

Le pipeline final obtient sur le test une AP de **0,428008**, une précision de **0,463415**, un rappel de **0,404255** et un F1 de **0,431818** au seuil gelé. Il produit 123 alertes : 57 départs détectés, 84 départs manqués et 66 fausses alertes. La référence constante obtient une AP de 0,159864 et manque les 141 départs.

L’évaluation est indépendante du réglage, car le seuil et le pipeline ont été gelés avant l’ouverture du test. Elle ne démontre ni causalité, ni bénéfice RH, ni performance prospective. Les alertes ne doivent pas automatiser une décision de carrière ; elles peuvent seulement soutenir une revue humaine encadrée.

## Audit de livraison

Le contrôle final vérifie :

- l’identité du modèle, de la configuration, du seuil et de leurs empreintes ;
- exactement 882 prédictions test, scores finis et métriques recalculées depuis les prédictions ;
- les effectifs 141 départs, 741 maintiens et 294 groupes ;
- l’absence d’adaptation après le test ;
- les deux figures, le rapport d’interprétation et la structure du notebook sans sortie d’erreur.

Le registre local `data/modelisation/revue_phase07.json` conserve le bilan de ces contrôles. Les artefacts individuels restent exclus de Git. La phase 8 pourra traiter l’audit des biais, l’explicabilité, la gouvernance et les recommandations RH sans retoucher rétroactivement cette évaluation.

```sh
.venv/bin/python scripts/verifier_phase07.py
.venv/bin/python -m pip check
git diff --check
```
