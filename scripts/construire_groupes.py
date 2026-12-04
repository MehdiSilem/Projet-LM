"""Construit les groupes de profils et compare les clés RH de 20 et 22 champs."""
import argparse
import hashlib
import json
import os
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

from assembler_rh_enquetes import ROOT

TABLE_HASH = '90b61622f3d1a3f6b83dff4470f88fc7b53c60972a7f35481ccce3712f40b3e1'


def group_id(row, columns):
    payload = json.dumps([[name, row[name]] for name in columns],
                         ensure_ascii=False, separators=(',', ':'), allow_nan=False)
    return hashlib.sha256(payload.encode('utf-8')).hexdigest()


def build_groups(table):
    records = table['records']
    full = sorted(name for name, source in table['schema']['sources'].items()
                  if source == 'general_data.csv' and name not in ('EmployeeID', 'Attrition'))
    main = [name for name in full if name not in ('NumCompaniesWorked', 'TotalWorkingYears')]
    if len(full) != 22 or len(main) != 20:
        raise ValueError('Champs de regroupement inattendus')
    groups = {'main': defaultdict(list), 'full': defaultdict(list)}
    manifest = []
    for row in sorted(records, key=lambda row: row['EmployeeID']):
        primary, alternate = group_id(row, main), group_id(row, full)
        manifest.append({'EmployeeID': row['EmployeeID'], 'group_id': primary,
                         'group_id_22_fields': alternate})
        groups['main'][primary].append(row)
        groups['full'][alternate].append(row)
    if len(manifest) != 4410 or len({row['EmployeeID'] for row in manifest}) != 4410:
        raise ValueError('Population ou unicité inattendue')
    summaries = {}
    for name, grouped in groups.items():
        summaries[name] = {
            'groups': len(grouped),
            'size_distribution': dict(sorted(Counter(map(len, grouped.values())).items())),
            'mixed_target_groups': sum(len({row['Attrition'] for row in members}) > 1 for members in grouped.values()),
            'all_departure_groups': sum(all(row['Attrition'] == 'Yes' for row in members) for members in grouped.values()),
            'all_stay_groups': sum(all(row['Attrition'] == 'No' for row in members) for members in grouped.values()),
        }
    if summaries['main']['size_distribution'] != {3: 1470} or summaries['full']['size_distribution'] != {1: 28, 2: 28, 3: 1442}:
        raise ValueError('Groupes différents de l’audit de référence')
    refinements = defaultdict(set)
    parents = defaultdict(set)
    for row in manifest:
        refinements[row['group_id']].add(row['group_id_22_fields'])
        parents[row['group_id_22_fields']].add(row['group_id'])
    if any(len(values) != 1 for values in parents.values()):
        raise ValueError('La clé de 22 champs ne raffine pas la clé principale')
    summaries['main_groups_split_by_full_key'] = sum(len(values) > 1 for values in refinements.values())
    return {'table_sha256': TABLE_HASH, 'main_columns': main, 'comparison_columns': full,
            'summary': summaries, 'records': manifest}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT / 'data/processed/table_analyse.json')
    parser.add_argument('--output', type=Path, default=ROOT / 'data/partitions/groupes_profils.json')
    args = parser.parse_args()
    content = args.input.read_bytes()
    if hashlib.sha256(content).hexdigest() != TABLE_HASH:
        raise ValueError('Table différente de la référence du protocole')
    result = build_groups(json.loads(content))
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
