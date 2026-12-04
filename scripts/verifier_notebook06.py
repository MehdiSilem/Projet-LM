"""Exécute le notebook depuis un noyau vide dans une copie temporaire."""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import nbformat
from nbclient import NotebookClient
from cadre_exploration import ROOT


def main():
    reports=['evaluation-reference.md','resultats-logistique.md','resultats-foret.md','comparaison-modeles.md']
    outputs=[ROOT/'docs'/name for name in reports]+list((ROOT/'docs/figures/phase-06').glob('*.png'))
    if len(outputs)!=6: raise ValueError('Inventaire des rapports/figures incorrect')
    with tempfile.TemporaryDirectory(prefix='humanforyou-notebook06-') as d:
        work=Path(d)
        for folder in ('scripts','docs','data/processed','data/partitions','data/modelisation'):
            shutil.copytree(ROOT/folder,work/folder,ignore=shutil.ignore_patterns('__pycache__'))
        (work/'notebooks').mkdir()
        for p in outputs: (work/p.relative_to(ROOT)).unlink()
        n=nbformat.read(ROOT/'notebooks/06_modelisation.ipynb',as_version=4)
        for cell in n.cells:
            if cell.cell_type=='code': cell.outputs=[];cell.execution_count=None
        NotebookClient(n,timeout=180,kernel_name='python3',resources={'metadata':{'path':str(work/'notebooks')}}).execute()
        nbformat.validate(n)
        if any(c.execution_count is None or any(o.output_type=='error' for o in c.outputs) for c in n.cells if c.cell_type=='code'):
            raise ValueError('Notebook incomplet')
        for p in outputs:
            if p.read_bytes()!=(work/p.relative_to(ROOT)).read_bytes(): raise ValueError('Sortie différente : '+p.name)
        nbformat.write(n,ROOT/'notebooks/06_modelisation.ipynb')
    result=dict(status='complete',cells=len(n.cells),code_cells=sum(c.cell_type=='code' for c in n.cells),
                reproduced_outputs={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in outputs})
    (ROOT/'data/modelisation/verification_notebook06.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Notebook validé, sorties effacées, noyau neuf, lancement depuis notebooks. Quatre rapports et deux figures reproduits à l’identique.')


if __name__=='__main__': main()
