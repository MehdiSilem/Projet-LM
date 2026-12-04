"""Régressions du contrôle d'inventaire dans des dossiers temporaires."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from verifier_livraison import verify

class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.file=self.root/'rapport.md'
        self.file.write_bytes(b'Rapport de reference\n')
        manifest={'files':{'rapport.md':{'bytes':self.file.stat().st_size,'sha256':hashlib.sha256(self.file.read_bytes()).hexdigest()}}}
        (self.root/'MANIFESTE.json').write_text(json.dumps(manifest))

    def test_valid(self):
        self.assertEqual(verify(self.root),1)

    def test_added_file(self):
        (self.root/'ajout.txt').write_text('ajout')
        with self.assertRaises(ValueError):verify(self.root)

    def test_missing_file(self):
        self.file.unlink()
        with self.assertRaises(ValueError):verify(self.root)

    def test_modified_same_size(self):
        content=self.file.read_bytes()
        self.file.write_bytes(b'X'+content[1:])
        with self.assertRaises(ValueError):verify(self.root)

    def test_nested_manifest(self):
        extra=self.root/'extra'
        extra.mkdir()
        (extra/'MANIFESTE.json').write_text('{}')
        with self.assertRaises(ValueError):verify(self.root)

if __name__=='__main__':unittest.main()
