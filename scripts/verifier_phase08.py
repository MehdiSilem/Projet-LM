"""Vérifie les livrables de phase 8 et restitue les diagnostics existants."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
import nbformat
from cadre_exploration import ROOT
from cadre_evaluation_finale import atomic_json
from verifier_explicabilite import main as verify_explanations
from verifier_disparites import main as verify_disparities
from verifier_test_final import main as verify_test

DOCS=['phase-08-recommandations.md','cadre-recommandations.md','explicabilite-modele.md','audit-disparites.md','recommandations-rh.md','pilotes-rh.md','ethique-responsabilite.md','revue-phase-08.md']

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def check_notebook(nb):
    nbformat.validate(nb)
    cells=[c for c in nb.cells if c.cell_type=='code']
    assert len(cells)==4
    assert [c.execution_count for c in cells]==[1,2,3,4], 'Notebook incomplet'
    assert all(c.outputs and not any(o.output_type=='error' for o in c.outputs) for c in cells)
    for cell in cells:
        for output in cell.outputs:
            content=output.get('data',{}).get('text/markdown','')
            if isinstance(content,list):content=''.join(content)
            for link in re.findall(r'\]\(([^)]+)\)',content):
                if not link.startswith(('https://','http://','#')):
                    assert (ROOT/'notebooks'/link.split('#')[0]).is_file(), f'Lien du notebook introuvable : {link}'

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--during-notebook',action='store_true');args=parser.parse_args()
    protected={str(p.relative_to(ROOT)):sha(p) for p in (ROOT/'data/modelisation/final').iterdir() if p.is_file()}
    verify_test();verify_explanations();verify_disparities()
    for name in DOCS:
        path=ROOT/'docs'/name
        content=path.read_text()
        for link in re.findall(r'\]\(([^)]+)\)',content):
            if not link.startswith(('https://','http://','#')):
                assert (path.parent/link.split('#')[0]).is_file(),link
    for path in ['data/recommandations/explicabilite.json','data/recommandations/disparites.json']:
        audit=json.loads((ROOT/path).read_text())
        for source,expected in audit['input_sha256'].items():assert sha(ROOT/source)==expected
    if not args.during_notebook:
        nb=nbformat.read(ROOT/'notebooks/08_recommandations.ipynb',as_version=4)
        check_notebook(nb)
        # Une cellule non exécutée doit être refusée.
        nb.cells[next(i for i,c in enumerate(nb.cells) if c.cell_type=='code')].execution_count=None
        try:check_notebook(nb)
        except AssertionError:pass
        else:raise AssertionError('Notebook incomplet accepté')
    assert protected=={p:sha(ROOT/p) for p in protected}
    result=dict(status='content_verified' if args.during_notebook else 'delivered_with_documented_reservations',checked_at_utc=datetime.now(timezone.utc).isoformat(),notebook_executed=not args.during_notebook,protected_sha256=protected,documents_sha256={n:sha(ROOT/'docs'/n) for n in DOCS},reservations=['Preuve historique du gel incomplète','Délibérations réelles et accords métier à recueillir','Pilotes non réalisés','Énergie et émissions non mesurées'])
    if not args.during_notebook:atomic_json(ROOT/'data/recommandations/revue_phase08.json',result)
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
