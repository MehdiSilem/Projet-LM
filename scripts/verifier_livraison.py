"""Contrôle un dossier extrait contre son manifeste (Python standard)."""
import hashlib
import json
from pathlib import Path

def verify(root):
    manifest=json.loads((root/'MANIFESTE.json').read_text())
    actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p!=root/'MANIFESTE.json'}
    expected=set(manifest['files'])
    if actual!=expected:raise ValueError('Inventaire de fichiers différent du manifeste')
    for name,item in manifest['files'].items():
        path=root/name
        if not path.resolve().is_relative_to(root.resolve()):raise ValueError('Chemin hors dossier')
        content=path.read_bytes()
        if len(content)!=item['bytes'] or hashlib.sha256(content).hexdigest()!=item['sha256']:
            raise ValueError(f'Intégrité incorrecte : {name}')
    return len(expected)

if __name__=='__main__':
    print(f'{verify(Path(__file__).resolve().parents[1])} fichiers conformes au manifeste.')
