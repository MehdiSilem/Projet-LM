"""Reconstruit les trois manifestes et contrôle la séparation des populations."""
import hashlib
import json
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

from assembler_rh_enquetes import ROOT


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    table_path = ROOT / 'data/processed/table_analyse.json'
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        groups_path = work / 'groupes_profils.json'
        partition_path = work / 'partition_developpement_test.json'
        folds_path = work / 'plis_validation.json'
        steps = [
            ('construire_groupes.py', ['--input', str(table_path)], groups_path),
            ('reserver_test.py', ['--table', str(table_path), '--groups', str(groups_path)], partition_path),
            ('construire_plis.py', ['--table', str(table_path), '--partition', str(partition_path)], folds_path),
        ]
        for script, arguments, output in steps:
            subprocess.run([sys.executable, str(ROOT / 'scripts' / script), *arguments,
                            '--output', str(output)], check=True, capture_output=True, text=True)
            delivered = ROOT / 'data/partitions' / output.name
            require(output.read_bytes() == delivered.read_bytes(), f'Manifeste différent — {output.name}')
            print(f'{output.name} — identique — {hashlib.sha256(output.read_bytes()).hexdigest()}')
        table = json.loads(table_path.read_text())
        groups = json.loads(groups_path.read_text())
        partition = json.loads(partition_path.read_text())
        folds = json.loads(folds_path.read_text())
    population = {row['EmployeeID'] for row in table['records']}
    sets = {name: {row['EmployeeID'] for row in partition['records'] if row['partition'] == name}
            for name in ('development', 'test')}
    require(len(partition['records']) == len(population) == 4410, 'Population ou unicité incorrecte')
    require(sets['development'] | sets['test'] == population and not sets['development'] & sets['test'], 'Partitions incohérentes')
    mapping = {row['EmployeeID']: row for row in groups['records']}
    for key in ('group_id', 'group_id_22_fields'):
        require(not {mapping[i][key] for i in sets['development']} & {mapping[i][key] for i in sets['test']}, 'Groupe partagé avec le test')
    require(len(folds['records']) == len(sets['development']) == 3528, 'Effectif des plis incorrect')
    require({row['EmployeeID'] for row in folds['records']} == sets['development'], 'Population des plis incorrecte')
    require(all(row['validation_fold'] in range(1, 6) for row in folds['records']), 'Numéro de pli invalide')
    targets = {row['EmployeeID']: row['Attrition'] for row in table['records'] if row['EmployeeID'] in sets['development']}
    validation_counts, training_counts = Counter(), Counter()
    for fold in range(1, 6):
        validation = {row['EmployeeID'] for row in folds['records'] if row['validation_fold'] == fold}
        training = {row['EmployeeID'] for row in folds['records'] if row['validation_fold'] != fold}
        require(not training & validation and training | validation == sets['development'], 'Chevauchement dans un pli')
        for key in ('group_id', 'group_id_22_fields'):
            require(not {mapping[i][key] for i in training} & {mapping[i][key] for i in validation}, 'Groupe partagé dans un pli')
        for subset in (training, validation):
            require({targets[i] for i in subset} == {'Yes', 'No'}, 'Classe absente')
        validation_counts.update(validation)
        training_counts.update(training)
    require(set(validation_counts.values()) == {1} and set(training_counts.values()) == {4}, 'Couverture des plis incorrecte')
    schema = table['schema']
    candidates = schema['candidate_predictors']
    optional = schema['optional_time_predictors']
    excluded = {schema['key'], schema['target']} | set(schema['control_constants']) | set(schema['personal_pending_review']) | set(schema['coverage_controls'])
    require(len(candidates) == len(set(candidates)) == 21 and optional == ['AmplitudeMoyenneHeures'], 'Variantes discordantes')
    require(not set(candidates + optional) & excluded, 'Champ réservé dans les prédicteurs')
    require(set(candidates + optional) | excluded == set(schema['types']), 'Rôles incomplets')
    print('Conforme — populations exhaustives, deux clés de groupes disjointes, test absent des plis, deux classes par pli, couverture 1/4 et rôles des 32 champs.')


if __name__ == '__main__':
    main()
