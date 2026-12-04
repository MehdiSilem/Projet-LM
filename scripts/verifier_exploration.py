"""Vérifie les agrégats et reproduit le notebook dans un espace temporaire."""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
from collections import Counter

import nbformat
from nbclient import NotebookClient
import numpy as np

from cadre_exploration import ROOT, load_development
from structure_exploration import AGGREGATES, inventory, validate


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_stats(stats, selected, field):
    values = [row[field] for row in selected if row[field] is not None]
    require(stats['available'] == len(values) and stats['missing'] == len(selected)-len(values), field)
    for key, q in [('minimum',0),('q1',.25),('median',.5),('q3',.75),('maximum',1)]:
        expected = float(np.quantile(values, q)) if values else None
        require(stats[key] == expected or (expected is not None and np.isclose(stats[key], expected, rtol=0, atol=1e-12)), f'Quantile {field}/{key}')


def check_counts(cell, selected, groups):
    n = len(selected)
    yes = sum(row['Attrition'] == 'Yes' for row in selected)
    expected = dict(employees=n, departures=yes, stays=n-yes,
                    groups=len({groups[row['EmployeeID']] for row in selected}),
                    rate=yes/n if n else None)
    require(all(cell[key] == value for key,value in expected.items()), 'Effectifs/taux/groupes discordants')
    for field in ('AmplitudeMoyenneHeures','JoursPointes','CouverturePointages'):
        if field in cell:
            check_stats(cell[field], selected, field)


def bucket(value, bounds):
    return sum(value > bound for bound in bounds)


def check_aggregates():
    rows,groups,_,schema,checks = load_development()
    inventory(ROOT)
    results = {name:json.loads((ROOT/'data/exploration'/f'{name}.json').read_text()) for name in AGGREGATES}
    validate(results, rows, schema)
    for result in results.values():
        require(result['checks'] == checks, 'Population des agrégats')
    for field,stats in results['description_developpement']['fields'].items():
        if 'median' in stats:
            check_stats(stats, rows, field)
        else:
            expected = Counter(row[field] for row in rows if row[field] is not None)
            require(expected == {item['value']:item['count'] for item in stats['categories']}, field)
            require(stats['missing'] == sum(row[field] is None for row in rows), field)
            require(stats['available'] == sum(expected.values()), field)
    for field,cells in results['enquetes_departs']['fields'].items():
        for cell in cells:
            check_counts(cell, [r for r in rows if r[field] == cell['level']], groups)
    for field,stats in results['caracteristiques_departs']['fields'].items():
        if stats['numeric']:
            bounds = sorted(set(np.quantile([r[field] for r in rows if r[field] is not None], [.25,.5,.75])))
            require(np.allclose(bounds,stats['boundaries'],rtol=0,atol=1e-12), field)
            for target,summary in stats['by_target'].items():
                check_stats(summary, [r for r in rows if r['Attrition']==target], field)
        for index,cell in enumerate(stats['levels']):
            if cell['label']=='Manquant':
                selected = [r for r in rows if r[field] is None]
            elif stats['numeric']:
                selected = [r for r in rows if r[field] is not None and bucket(r[field],bounds)==index]
            else:
                selected = [r for r in rows if str(r[field])==cell['label']]
            check_counts(cell, selected, groups)
    amp = results['amplitudes_departs']
    check_counts(amp['overall'], rows, groups)
    require(amp['valid_pairs']==sum(r['JoursPointes'] for r in rows)==833292, 'Paires valides')
    for target,cell in amp['by_target'].items():
        check_counts(cell, [r for r in rows if r['Attrition']==target], groups)
    bounds = sorted(set(np.quantile([r['AmplitudeMoyenneHeures'] for r in rows],[.25,.5,.75])))
    require(np.allclose(bounds,amp['boundaries'],rtol=0,atol=1e-12), 'Bornes amplitude')
    for index,cell in enumerate(amp['amplitude_levels']):
        check_counts(cell, [r for r in rows if bucket(r['AmplitudeMoyenneHeures'],bounds)==index], groups)
    for field,cells in amp['surveys'].items():
        for cell in cells:
            check_counts(cell, [r for r in rows if r[field]==cell['level']], groups)
    consolidation = results['consolidation_exploration']
    require(consolidation['amplitude_boundaries']==amp['boundaries'], 'Bornes réutilisées')
    require(consolidation['tenure_boundaries']==results['caracteristiques_departs']['fields']['YearsAtCompany']['boundaries'], 'Ancienneté')
    for pair in consolidation['correlations']:
        selected = [r for r in rows if r[pair['first']] is not None and r[pair['second']] is not None]
        ranks = []
        for field in (pair['first'],pair['second']):
            _,inverse,counts=np.unique([r[field] for r in selected],return_inverse=True,return_counts=True)
            ranks.append((np.cumsum(counts)-(counts-1)/2)[inverse])
        require(abs(np.corrcoef(*ranks)[0,1]-pair['rho'])<1e-12, 'Spearman')
        require(pair['employees']==len(selected) and pair['groups']==len({groups[r['EmployeeID']] for r in selected}), 'Population par paire')
    for field,cross in consolidation['crosses'].items():
        for cell in cross['cells']:
            selected=[]
            for row in rows:
                tenure = bucket(row['YearsAtCompany'],consolidation['tenure_boundaries'])+1
                value=row[field]
                level = 'Q'+str(bucket(value,bounds)+1) if field=='AmplitudeMoyenneHeures' else ('Manquant' if value is None else str(value))
                if tenure==cell['tenure_class'] and level==cell['level']:
                    selected.append(row)
            check_counts(cell,selected,groups)
    print('Conforme : cinq agrégats, distributions, taux, groupes, quantiles, 55 corrélations et 48 cellules de croisements.')


def main():
    check_aggregates()
    outputs = inventory(ROOT)
    with tempfile.TemporaryDirectory(prefix='humanforyou-exploration-') as directory:
        work=Path(directory)
        shutil.copytree(ROOT/'scripts',work/'scripts',ignore=shutil.ignore_patterns('__pycache__'))
        (work/'docs').mkdir()
        (work/'notebooks').mkdir()
        for folder in ('data/processed','data/partitions'):
            shutil.copytree(ROOT/folder,work/folder)
        notebook=nbformat.read(ROOT/'notebooks/05_exploration.ipynb',as_version=4)
        for cell in notebook.cells:
            if cell.cell_type=='code':
                cell.outputs=[]
                cell.execution_count=None
        # Aucun livrable précédent dans ce dossier. Nouveau noyau pour l’exécution.
        NotebookClient(notebook,timeout=180,kernel_name='python3',resources={'metadata':{'path':str(work/'notebooks')}}).execute()
        nbformat.validate(notebook)
        require(all(c.execution_count is not None for c in notebook.cells if c.cell_type=='code'), 'Cellule non exécutée')
        require(not any(o.output_type=='error' for c in notebook.cells if c.cell_type=='code' for o in c.outputs), 'Erreur notebook')
        for original in outputs:
            reproduced=work/original.relative_to(ROOT)
            require(reproduced.read_bytes()==original.read_bytes(), f'Reproduction discordante : {original.name}')
        print(f'Reproduction identique : {len(outputs)} fichiers (JSON, rapports, PNG), noyau neuf, sorties effacées, répertoire notebooks.')
        # Contrôle négatif sur une référence altérée, sans toucher à la livraison.
        altered=work/'data/partitions/plis_validation.json'
        altered.write_bytes(altered.read_bytes()+b' ')
        try:
            load_development(work)
        except ValueError as error:
            require('Empreinte discordante' in str(error), 'Mauvais rejet')
        else:
            raise ValueError('Référence altérée acceptée')
        nbformat.write(notebook,ROOT/'notebooks/05_exploration.ipynb')
        print('Référence altérée rejetée. Notebook exécuté livré. Sources et partitions de travail préservées.')
    for path in sorted(outputs):
        print(hashlib.sha256(path.read_bytes()).hexdigest(), path.relative_to(ROOT))


if __name__=='__main__':
    main()
