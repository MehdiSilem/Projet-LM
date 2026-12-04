"""Construit cinq plis stratifiés par groupes sur le développement réservé."""
import argparse
import hashlib
import json
import os
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

from assembler_rh_enquetes import ROOT
from construire_groupes import TABLE_HASH
from reserver_test import SEED

PARTITION_HASH = 'd3871cf3f66e98430826b48c469a52dc5b44871368adb1f764ee022977aef05c'


def build_folds(table, partition):
    development = [row for row in partition['records'] if row['partition'] == 'development']
    test = [row for row in partition['records'] if row['partition'] == 'test']
    ids = {row['EmployeeID'] for row in development}
    if len(development) != 3528 or len(ids) != 3528 or ids & {row['EmployeeID'] for row in test}:
        raise ValueError('Population de développement invalide')
    if {row['group_id'] for row in development} & {row['group_id'] for row in test}:
        raise ValueError('Groupe commun au développement et au test')
    targets = {row['EmployeeID']: row['Attrition'] for row in table['records'] if row['EmployeeID'] in ids}
    if targets.keys() != ids:
        raise ValueError('Cibles de développement manquantes')
    members = defaultdict(list)
    for row in development:
        members[row['group_id']].append(row['EmployeeID'])
    strata = defaultdict(list)
    for group, employees in members.items():
        labels = {targets[key] for key in employees}
        if len(employees) != 3 or len(labels) != 1:
            raise ValueError('Groupes homogènes de trois attendus')
        strata[next(iter(labels))].append(group)
    if {key: len(value) for key, value in strata.items()} != {'Yes': 190, 'No': 986}:
        raise ValueError('Strates de développement inattendues')
    assignments = {}
    for groups in strata.values():
        ranked = sorted(groups, key=lambda group: (
            hashlib.sha256(f'{SEED}|cv|{group}'.encode()).hexdigest(), group))
        for index, group in enumerate(ranked):
            assignments[group] = index % 5 + 1
    records = [dict(row, validation_fold=assignments[row['group_id']])
               for row in sorted(development, key=lambda row: row['EmployeeID'])]
    summaries = []
    for fold in range(1, 6):
        summary = {'fold': fold}
        for role in ('training', 'validation'):
            subset = [row for row in records if (row['validation_fold'] == fold) == (role == 'validation')]
            counts = Counter(targets[row['EmployeeID']] for row in subset)
            if set(counts) != {'Yes', 'No'}:
                raise ValueError('Classe absente d’un pli')
            summary[role] = {'employees': len(subset), 'groups': len({row['group_id'] for row in subset}),
                             'departures': counts['Yes'], 'stays': counts['No'],
                             'departure_rate': counts['Yes'] / len(subset)}
        summaries.append(summary)
    return {'table_sha256': TABLE_HASH, 'partition_sha256': PARTITION_HASH,
            'method': 'stratified_group_sha256_round_robin_v1', 'seed': SEED,
            'n_splits': 5, 'summary': summaries, 'records': records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--table', type=Path, default=ROOT / 'data/processed/table_analyse.json')
    parser.add_argument('--partition', type=Path, default=ROOT / 'data/partitions/partition_developpement_test.json')
    parser.add_argument('--output', type=Path, default=ROOT / 'data/partitions/plis_validation.json')
    args = parser.parse_args()
    inputs = []
    for path, expected in ((args.table, TABLE_HASH), (args.partition, PARTITION_HASH)):
        content = path.read_bytes()
        if hashlib.sha256(content).hexdigest() != expected:
            raise ValueError(f'Empreinte discordante — {path}')
        inputs.append(json.loads(content))
    result = build_folds(*inputs)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=args.output.parent, delete=False) as handle:
            temporary = Path(handle.name)
            json.dump(result, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write('\n')
        os.replace(temporary, args.output)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(json.dumps(result['summary'], ensure_ascii=False, indent=2))
    print(f'SHA-256 du manifeste — {hashlib.sha256(args.output.read_bytes()).hexdigest()}')


if __name__ == '__main__':
    main()
