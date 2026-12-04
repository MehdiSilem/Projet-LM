"""Essais négatifs du contrat de structure, sans modifier les livrables."""
import copy
import json
import shutil
import tempfile
from pathlib import Path
from cadre_exploration import ROOT, load_development
from structure_exploration import AGGREGATES, inventory, validate


def main():
    rows,_,_,schema,_ = load_development()
    results = {n:json.loads((ROOT/'data/exploration'/f'{n}.json').read_text()) for n in AGGREGATES}
    validate(results, rows, schema)
    mutations = {
        'agrégat absent': lambda r:r.pop('enquetes_departs'),
        'champ absent': lambda r:r['description_developpement']['fields'].pop('Age'),
        'niveau absent': lambda r:r['enquetes_departs']['fields']['JobSatisfaction'].pop(),
        'niveau dupliqué': lambda r:r['enquetes_departs']['fields']['JobSatisfaction'].append(r['enquetes_departs']['fields']['JobSatisfaction'][0]),
        'corrélations vides': lambda r:r['consolidation_exploration'].update(correlations=[]),
        'paire absente': lambda r:r['consolidation_exploration']['correlations'].pop(),
        'paire dupliquée': lambda r:r['consolidation_exploration']['correlations'].append(r['consolidation_exploration']['correlations'][0]),
        'croisements vides': lambda r:r['consolidation_exploration'].update(crosses={}),
        'cellule absente': lambda r:r['consolidation_exploration']['crosses']['BusinessTravel']['cells'].pop(),
        'cellule dupliquée': lambda r:r['consolidation_exploration']['crosses']['BusinessTravel']['cells'].append(r['consolidation_exploration']['crosses']['BusinessTravel']['cells'][0]),
    }
    for label, mutate in mutations.items():
        altered=copy.deepcopy(results)
        mutate(altered)
        try:
            validate(altered, rows, schema)
        except ValueError:
            print('Rejet conforme :', label)
        else:
            raise AssertionError('Altération acceptée : '+label)
    with tempfile.TemporaryDirectory() as d:
        work=Path(d)
        for original in inventory(ROOT):
            target=work/original.relative_to(ROOT)
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(original,target)
        for relative in ['data/exploration/enquetes_departs.json','docs/enquetes-departs.md','docs/figures/phase-05/enquetes-departs.png']:
            target=work/relative
            content=target.read_bytes()
            target.unlink()
            try:
                inventory(work)
            except ValueError:
                print('Rejet conforme : fichier absent',relative)
            else:
                raise AssertionError('Fichier absent accepté')
            target.write_bytes(content)
    print('13 essais négatifs réussis, structure nominale conforme.')


if __name__=='__main__':
    main()
