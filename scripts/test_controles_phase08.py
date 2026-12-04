"""Régressions : registres altérés en mémoire, sans modifier les fichiers."""
import contextlib
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch
import verifier_disparites as disparities
import verifier_explicabilite as explanations
from restitution_phase08 import notebook_markdown

class Controls(unittest.TestCase):
    def reject(self,module,filename,mutate):
        target=(module.ROOT/'data/recommandations'/filename).resolve()
        original=Path.read_text
        payload=json.loads(original(target))
        mutate(payload)
        def read(path,*args,**kwargs):
            return json.dumps(payload) if path.resolve()==target else original(path,*args,**kwargs)
        with patch.object(Path,'read_text',read),contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises((AssertionError,KeyError)):
                module.main()

    def test_disparities_corruptions(self):
        cases={
            'gap':lambda d:d['dimensions']['Age'][0]['rates']['recall'].__setitem__('gap_points',999),
            'rates':lambda d:d['dimensions']['Age'][0].__setitem__('rates',{}),
            'global':lambda d:d['global_result']['counts'].__setitem__('tp',999),
            'counts':lambda d:d['dimensions']['Age'][0]['counts'].__setitem__('departures',999),
            'missing_category':lambda d:d['dimensions']['Age'].pop(),
            'duplicate_category':lambda d:d['dimensions']['Age'].append(d['dimensions']['Age'][0]),
            'threshold':lambda d:d.__setitem__('threshold',0.5),
        }
        for name,change in cases.items():
            with self.subTest(name=name):self.reject(disparities,'disparites.json',change)

    def test_explanation_corruptions(self):
        cases={
            'variable':lambda d:d['results'][0].__setitem__('variable','CHAMP_INEXISTANT'),
            'block':lambda d:d['results'][-1].__setitem__('fields',['Age']),
            'rank':lambda d:d['results'][0].__setitem__('rank',999),
            'mdi':lambda d:d['results'][0].__setitem__('mdi',0.5),
            'seed':lambda d:d.__setitem__('seed',7),
            'baseline':lambda d:d.__setitem__('baseline_ap',0.99),
            'permutation':lambda d:d['permutations'].__setitem__(0,list(range(882))),
        }
        for name,change in cases.items():
            with self.subTest(name=name):self.reject(explanations,'explicabilite.json',change)

    def test_notebook_links(self):
        text=notebook_markdown('explicabilite-modele.md')
        self.assertIn('](../docs/consolidation-exploration.md)',text)
        self.assertIn('](../docs/figures/phase-08/importances-permutation.png)',text)

if __name__=='__main__':unittest.main()
