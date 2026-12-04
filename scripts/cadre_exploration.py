"""Charge uniquement le développement après contrôle des références de phase 4."""
import hashlib
import json
from collections import Counter

from assembler_rh_enquetes import ROOT
from construire_groupes import TABLE_HASH
from construire_plis import PARTITION_HASH
from reserver_test import GROUPS_HASH

FOLDS_HASH = '77acf329d4732b3ff876c8e2c816ec1f9fdb131bffc7c071664e0fee9eaad913'


def load_development(root=ROOT):
    references = {
        'table': ('data/processed/table_analyse.json', TABLE_HASH),
        'groups': ('data/partitions/groupes_profils.json', GROUPS_HASH),
        'partition': ('data/partitions/partition_developpement_test.json', PARTITION_HASH),
        'folds': ('data/partitions/plis_validation.json', FOLDS_HASH),
    }
    loaded = {}
    for name, (relative_path, expected) in references.items():
        content = (root / relative_path).read_bytes()
        if hashlib.sha256(content).hexdigest() != expected:
            raise ValueError(f'Empreinte discordante — {relative_path}')
        loaded[name] = json.loads(content)
    assignments = loaded['partition']['records']
    selected = {row['EmployeeID'] for row in assignments if row['partition'] == 'development'}
    reserved = {row['EmployeeID'] for row in assignments if row['partition'] == 'test'}
    development = [row for row in loaded['table']['records'] if row['EmployeeID'] in selected]
    actual = {row['EmployeeID'] for row in development}
    group_map = {row['EmployeeID']: row['group_id'] for row in loaded['groups']['records'] if row['EmployeeID'] in selected}
    fold_map = {row['EmployeeID']: row['validation_fold'] for row in loaded['folds']['records']}
    counts = Counter(row['Attrition'] for row in development)
    if len(development) != 3528 or len(actual) != 3528 or actual != selected or actual & reserved:
        raise ValueError('Population d’exploration incorrecte')
    if group_map.keys() != actual or fold_map.keys() != actual or len(set(group_map.values())) != 1176:
        raise ValueError('Groupes ou plis discordants')
    if counts != {'Yes': 570, 'No': 2958}:
        raise ValueError('Effectifs de cible inattendus')
    checks = {'employees': len(development), 'groups': len(set(group_map.values())),
              'departures': counts['Yes'], 'stays': counts['No'],
              'test_overlap': len(actual & reserved),
              'verified_sha256': {name: expected for name, (_, expected) in references.items()}}
    return development, group_map, fold_map, loaded['table']['schema'], checks


if __name__ == '__main__':
    *_, checks = load_development()
    print(json.dumps(checks, ensure_ascii=False, indent=2))
