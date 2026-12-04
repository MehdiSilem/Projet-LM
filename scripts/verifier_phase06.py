"""Reproduit les 140 ajustements dans un dossier temporaire et trace la revue."""
import hashlib
import json
import shutil
import tempfile
from pathlib import Path
import numpy as np
from cadre_exploration import ROOT,load_development
from evaluation_modelisation import evaluate
from evaluer_logistique import factory as logistic_factory
from evaluer_foret import factory as forest_factory
from comparer_modeles import load_runs,consolidate

ATOL=1e-12


def require(value,message):
    if not value: raise ValueError(message)


def compare_values(a,b,path='summary'):
    if isinstance(a,dict):
        require(set(a)==set(b),path)
        for k in a: compare_values(a[k],b[k],path+'.'+k)
    elif isinstance(a,list):
        require(len(a)==len(b),path)
        for i,(x,y) in enumerate(zip(a,b)): compare_values(x,y,path+f'[{i}]')
    elif isinstance(a,float):
        require(np.isclose(a,b,rtol=0,atol=ATOL),path)
    else: require(a==b,path)


def main():
    runs=load_runs()
    require(len(runs)==28 and all(r['status']=='complete' for r in runs),'Inventaire incomplet')
    _,_,_,_,checks=load_development()
    fingerprints={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in (ROOT/'scripts').glob('*.py')}
    inventory=[]
    for p in (ROOT/'data/modelisation/runs').glob('*/*/run.json'):
        r=json.loads(p.read_text())
        inventory.append(dict(configuration_id=r['configuration_id'],run_id=r['run_id'],purpose=r['purpose'],family=r['configuration']['family'],folds=len(r['folds']),status=r['status']))
    initial=[r for r in inventory if r['family'] in ('logistic','forest') and r['purpose']=='initial']
    require(len(initial)==28 and sum(r['folds'] for r in initial)==140,'Budget initial discordant')
    report=dict(status='running',absolute_tolerance=ATOL,relative_tolerance=0,checks=checks,
                source_sha256=fingerprints,register_inventory=inventory,reproductions=[],baseline=None)
    output=ROOT/'data/modelisation/verification_phase06.json'
    def save(): output.write_text(json.dumps(report,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    save()
    with tempfile.TemporaryDirectory(prefix='humanforyou-phase06-') as d:
        work=Path(d)
        for folder in ('data/processed','data/partitions'): shutil.copytree(ROOT/folder,work/folder)
        repeated=[]
        for n,original in enumerate(runs,1):
            c=original['configuration']
            factory=logistic_factory if c['family']=='logistic' else forest_factory
            result,path=evaluate(c,lambda c=c,factory=factory:factory(c),purpose='verification',root=work)
            require(result['status']=='complete','Échec de reproduction')
            compare_values(original['summary'],result['summary'])
            for a,b in zip(original['folds'],result['folds']):
                for key in ('fold','metrics','parameters','feature_names','feature_sources','encoded_columns','diagnostics','training_class_counts','effective_class_weights','warnings','threadpools'):
                    compare_values(a[key],b[key],key)
                for key in ('iterations','tree_count','tree_depths'):
                    if key in a: compare_values(a[key],b[key],key)
            old=json.loads((ROOT/original['path']/'predictions.json').read_text())
            new=json.loads((path/'predictions.json').read_text())
            compare_values(old,new,'predictions')
            difference=max(abs(a['score']-b['score']) for a,b in zip(old,new))
            report['reproductions'].append(dict(configuration_id=original['configuration_id'],original_run_id=original['run_id'],verification_run_id=result['run_id'],folds=5,max_probability_difference=difference,summary=result['summary'],fit_seconds=sum(f['fit_seconds'] for f in result['folds'])))
            repeated.append(result);save()
            print(f'{n}/28 : {c["family"]}, horaires={c["with_hours"]}, métriques conformes, écart maximal={difference:.3g}',flush=True)
        base,path=evaluate({'family':'constant','score':0.0},purpose='verification',root=work)
        pointer=json.loads((ROOT/'data/modelisation/reference.json').read_text())
        original_base=json.loads((ROOT/pointer['path']/'run.json').read_text())
        compare_values(original_base['summary'],base['summary'])
        report['baseline']=dict(run_id=base['run_id'],folds=5,summary=base['summary'])
        a,b=consolidate(runs),consolidate(repeated)
        for key in ('ranking','pairs','winners','complete','incomplete'): compare_values(a[key],b[key],key)
        # Échec explicite d’une comparaison de probabilités altérées.
        try: compare_values([.25],[.26],'negative_control')
        except ValueError: report['altered_probability_rejected']=True
        else: raise ValueError('Comparaison tolère une altération')
    report['status']='complete'
    report['reproduced_classifier_fits']=sum(r['folds'] for r in report['reproductions'])
    report['max_probability_difference']=max(r['max_probability_difference'] for r in report['reproductions'])
    save()
    print('Revue complète : 140 ajustements de reproduction et cinq références, classement et candidats identiques. Registres initiaux préservés.')


if __name__=='__main__': main()
