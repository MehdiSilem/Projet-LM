"""Assemble une copie de lecture sans data ni environnement Python."""
import hashlib
import json
import re
import shutil
import tempfile
import zipfile
from pathlib import Path
from verifier_livraison import verify

ROOT=Path(__file__).resolve().parents[1]

def main():
    destination=ROOT/'livraison'
    destination.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='hfy-remise-') as tmp:
        bundle=Path(tmp)/'HumanForYou-remise'
        bundle.mkdir()
        files=[ROOT/n for n in ['README.md','PLAN.md','GUIDE_REMISE.md','requirements.txt','.gitignore']]
        for folder,suffixes in [('docs',{'.md','.json','.txt','.png'}),('scripts',{'.py'}),('notebooks',{'.ipynb','.html'})]:
            files.extend(p for p in (ROOT/folder).rglob('*') if p.is_file() and p.suffix in suffixes and '__pycache__' not in p.parts)
        for path in sorted(files):
            target=bundle/path.relative_to(ROOT)
            target.parent.mkdir(parents=True,exist_ok=True)
            if path.suffix=='.ipynb' and path.name!='09_restitution.ipynb':
                nb=json.loads(path.read_text())
                nb['metadata']={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}
                for c in nb['cells']:
                    c['metadata']={}
                    if c['cell_type']=='code':c['outputs']=[];c['execution_count']=None
                target.write_text(json.dumps(nb,ensure_ascii=False,indent=1)+'\n')
            else:shutil.copy2(path,target)
        # Contrôle des liens Markdown hors blocs de code ; liens data intentionnellement non livrés en texte brut.
        for path in bundle.rglob('*.md'):
            text=path.read_text()
            for link in re.findall(r'\]\(([^)]+)\)',text):
                if link.startswith(('https://','http://','#')):continue
                if not (path.parent/link.split('#')[0]).is_file():raise ValueError(f'Lien absent : {path.name} -> {link}')
        for path in bundle.rglob('*'):
            if not path.is_file() or path.suffix=='.png':continue
            content=path.read_text()
            if re.search(r'/Users/ma[c]/|/private/var/folder[s]/|gh[pousr]_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9]{30,}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----',content):
                raise ValueError(f'Motif à examiner avant partage : {path.relative_to(bundle)}')
        inventory={p.relative_to(bundle).as_posix():{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(bundle.rglob('*')) if p.is_file()}
        manifest={'date':'2026-12-05','status':'prepared_with_reservations_not_sent','historical_notebook_outputs_removed':True,'data_included':False,'files':inventory}
        (bundle/'MANIFESTE.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
        count=verify(bundle)
        probe=bundle/'GUIDE_REMISE.md';original=probe.read_bytes();probe.write_bytes(original+b'\nmutation de test\n')
        try:verify(bundle)
        except ValueError:pass
        else:raise AssertionError('Altération acceptée')
        probe.write_bytes(original);verify(bundle)
        archive=destination/'HumanForYou-remise.zip'
        with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
            for path in sorted(bundle.rglob('*')):
                if path.is_file():z.write(path,Path('HumanForYou-remise')/path.relative_to(bundle))
        with tempfile.TemporaryDirectory(prefix='hfy-extraction-') as extraction:
            with zipfile.ZipFile(archive) as z:
                assert z.testzip() is None
                z.extractall(extraction)
            assert verify(Path(extraction)/'HumanForYou-remise')==count
        (destination/'MANIFESTE.json').write_bytes((bundle/'MANIFESTE.json').read_bytes())
        sha=hashlib.sha256(archive.read_bytes()).hexdigest()
        (destination/'HumanForYou-remise.zip.sha256').write_text(f'{sha}  HumanForYou-remise.zip\n')
        print(f'Archive contrôlée après extraction : {count} fichiers + manifeste ; altération rejetée. SHA-256 : {sha}')

if __name__=='__main__':main()
