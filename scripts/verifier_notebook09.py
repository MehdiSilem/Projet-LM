"""Exécute la restitution avec le Python courant et contrôle liens et artefacts."""
import copy
import hashlib
import re
import sys
import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager
from cadre_exploration import ROOT

def validate(nb):
    nbformat.validate(nb)
    codes=[c for c in nb.cells if c.cell_type=='code']
    assert len(codes)==8
    assert [c.execution_count for c in codes]==list(range(1,9))
    assert all(c.outputs and all(o.output_type!='error' for o in c.outputs) for c in codes)
    markdown='\n'.join(c.source for c in nb.cells if c.cell_type=='markdown')
    anchors=set(re.findall(r'<a id="([^"]+)"',markdown))
    for link in re.findall(r'\]\(([^)]+)\)',markdown):
        if link.startswith('#'):
            assert link[1:] in anchors,link
        elif not link.startswith(('https://','http://')):
            assert (ROOT/'notebooks'/link.split('#')[0]).is_file(),link

def main():
    path=ROOT/'notebooks/09_restitution.ipynb'
    files=list((ROOT/'data/modelisation/final').glob('*'))
    before={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in files if p.is_file()}
    nb=nbformat.read(path,4)
    for cell in nb.cells:
        if cell.cell_type=='code':cell.outputs=[];cell.execution_count=None
    manager=KernelManager(kernel_name='python3')
    manager.kernel_spec.argv=[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}']
    NotebookClient(nb,km=manager,timeout=180,resources={'metadata':{'path':str(ROOT/'notebooks')}}).execute()
    validate(nb)
    broken=copy.deepcopy(nb)
    next(c for c in broken.cells if c.cell_type=='code').execution_count=None
    try:validate(broken)
    except AssertionError:pass
    else:raise AssertionError('Exécution incomplète acceptée')
    broken=copy.deepcopy(nb)
    broken.cells.append(nbformat.v4.new_markdown_cell('[Lien](missing-report.md)'))
    try:validate(broken)
    except AssertionError:pass
    else:raise AssertionError('Lien absent accepté')
    assert before=={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in before}
    nbformat.write(nb,path)
    print('Huit cellules exécutées ; liens et ancres contrôlés ; deux cas négatifs rejetés ; artefacts finaux inchangés.')

if __name__=='__main__':main()
