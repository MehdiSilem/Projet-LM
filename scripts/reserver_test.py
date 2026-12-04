"""Réserve 20 % des groupes par stratification déterministe sur leur cible."""
import argparse
import hashlib
import json
import os
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

from assembler_rh_enquetes import ROOT
from construire_groupes import TABLE_HASH

GROUPS_HASH = '51bdf40547cf6f6672d29c6b4b57604ecbe2baf33939ffa36fff5b56298782fc'
SEED = 42


def partition(table, groups):
    targets = {row['EmployeeID']: row['Attrition'] for row in table['records']}
    members = defaultdict(list)
    ids = [row['EmployeeID'] for row in groups['records']]
    if len(ids) != len(set(ids)) or set(ids) != set(targets):
        raise ValueError('Population du manifeste discordante')
    for row in groups['records']:
        members[row['group_id']].append(row['EmployeeID'])
    strata = defaultdict(list)
    for group, employees in members.items():
        labels = {targets[key] for key in employees}
        if len(employees) != 3 or len(labels) != 1:
            raise ValueError('La méthode exige des groupes de trois à cible homogène')
        strata[next(iter(labels))].append(group)
    if {label: len(values) for label, values in strata.items()} != {'Yes': 237, 'No': 1233}:
        raise ValueError('Strates inattendues')
    selected = set()
    allocation = {'Yes': 47, 'No': 247}
    for label, values in strata.items():
        ranked = sorted(values, key=lambda group: (
            hashlib.sha256(f'{SEED}|{group}'.encode('utf-8')).hexdigest(), group))
        selected.update(ranked[:allocation[label]])
    records = [{'EmployeeID': row['EmployeeID'], 'group_id': row['group_id'],
                'partition': 'test' if row['group_id'] in selected else 'development'}
               for row in sorted(groups['records'], key=lambda row: row['EmployeeID'])]
    summary = {}
    for name in ('development', 'test'):
        subset = [row for row in records if row['partition'] == name]
        counts = Counter(targets[row['EmployeeID']] for row in subset)
        summary[name] = {'employees': len(subset), 'groups': len({row['group_id'] for row in subset}),
                         'departures': counts['Yes'], 'stays': counts['No'],
                         'departure_rate': counts['Yes'] / len(subset)}
    assignments = defaultdict(set)
    for row in records:
        assignments[row['group_id']].add(row['partition'])
    if any(len(values) != 1 for values in assignments.values()) or summary['test']['employees'] != 882:
        raise ValueError('Partition invalide')
    return {'table_sha256': TABLE_HASH, 'groups_sha256': GROUPS_HASH,
            'method': 'stratified_sha256_rank_v1', 'seed': SEED, 'test_fraction': 0.2,
            'test_groups_by_target': allocation, 'summary': summary, 'records': records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--table', type=Path, default=ROOT / 'data/processed/table_analyse.json')
    parser.add_argument('--groups', type=Path, default=ROOT / 'data/partitions/groupes_profils.json')
    parser.add_argument('--output', type=Path, default=ROOT / 'data/partitions/partition_developpement_test.json')
    args = parser.parse_args()
    inputs = []
    for path, expected in ((args.table, TABLE_HASH), (args.groups, GROUPS_HASH)):
        content = path.read_bytes()
        if hashlib.sha256(content).hexdigest() != expected:
            raise ValueError(f'Empreinte de référence discordante — {path}')
        inputs.append(json.loads(content))
    result = partition(*inputs)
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
