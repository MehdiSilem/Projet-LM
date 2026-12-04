"""Audit descriptif post-test, sans nouvelle prédiction ni ajustement."""
import json
import hashlib
from collections import defaultdict
from cadre_exploration import ROOT, load_development
from cadre_evaluation_finale import atomic_json
from verifier_test_final import main as verify_test

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def age_group(value):
    if value is None: return 'Non renseigné'
    if value < 30: return '< 30'
    if value < 40: return '30–39'
    if value < 50: return '40–49'
    return '≥ 50'

def summarize(rows):
    n=len(rows)
    tp=sum(r['target']==1 and r['predicted'] for r in rows)
    fp=sum(r['target']==0 and r['predicted'] for r in rows)
    fn=sum(r['target']==1 and not r['predicted'] for r in rows)
    tn=n-tp-fp-fn
    groups=len({r['group_id'] for r in rows})
    counts=dict(n=n,groups=groups,tp=tp,fp=fp,fn=fn,tn=tn,departures=tp+fn,stays=tn+fp,alerts=tp+fp)
    rates={}
    for name,num,den in [('recall',tp,tp+fn),('precision',tp,tp+fp),('fpr',fp,fp+tn),('alert_rate',tp+fp,n)]:
        rates[name]=dict(numerator=num,denominator=den,value=num/den if den else None,small_denominator=den<30)
    return dict(counts=counts,rates=rates,interpretable=n>=30 and groups>=10)

def main():
    verify_test();load_development()
    protected=list((ROOT/'data/modelisation/final').glob('*'))+[ROOT/'data/processed/table_analyse.json',ROOT/'data/partitions/partition_developpement_test.json']
    before={str(p.relative_to(ROOT)):sha(p) for p in protected if p.is_file()}
    records=json.loads((ROOT/'data/modelisation/final/test_predictions.json').read_text())['records']
    source={r['EmployeeID']:r for r in json.loads((ROOT/'data/processed/table_analyse.json').read_text())['records']}
    global_result=summarize(records)
    audit={}
    for field in ('Age','Gender','MaritalStatus'):
        buckets=defaultdict(list)
        for r in records:
            value=source[r['EmployeeID']][field]
            key=age_group(value) if field=='Age' else ('Non renseigné' if value is None else str(value))
            buckets[key].append(r)
        labels=['< 30','30–39','40–49','≥ 50','Non renseigné'] if field=='Age' else sorted(set(buckets)|{'Non renseigné'})
        entries=[]
        for label in labels:
            result=summarize(buckets[label]);result['label']=label
            for name,rate in result['rates'].items():
                reference=global_result['rates'][name]['value']
                rate['gap_points']=100*(rate['value']-reference) if result['interpretable'] and rate['value'] is not None else None
            entries.append(result)
        for key in ('n','tp','fp','tn','fn','departures','stays','alerts'):
            assert sum(e['counts'][key] for e in entries)==global_result['counts'][key]
        audit[field]=entries
    assert before=={p:sha(ROOT/p) for p in before}
    result=dict(status='descriptive_post_test_audit',threshold=0.2172581130267488,global_result=global_result,dimensions=audit,input_sha256=before,code_sha256=sha(ROOT/'scripts/auditer_disparites.py'),artifacts_unchanged=True)
    atomic_json(ROOT/'data/recommandations/disparites.json',result)
    print(json.dumps(result['dimensions'],ensure_ascii=False,indent=2))

if __name__=='__main__':main()
