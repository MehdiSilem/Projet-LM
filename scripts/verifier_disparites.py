"""Recalcul indépendant des matrices par sous-groupe depuis les prédictions."""
import json
import hashlib
from sklearn.metrics import confusion_matrix
from cadre_exploration import ROOT

def main():
    audit=json.loads((ROOT/'data/recommandations/disparites.json').read_text())
    for path,expected in audit['input_sha256'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==expected
    rows=json.loads((ROOT/'data/modelisation/final/test_predictions.json').read_text())['records']
    source={r['EmployeeID']:r for r in json.loads((ROOT/'data/processed/table_analyse.json').read_text())['records']}
    bounds={'< 30':(-float('inf'),30),'30–39':(30,40),'40–49':(40,50),'≥ 50':(50,float('inf'))}
    assert set(audit['dimensions'])=={'Age','Gender','MaritalStatus'}
    assert audit['threshold']==json.loads((ROOT/'data/modelisation/final/final_manifest.json').read_text())['threshold']
    def check_summary(entry, selected, reference=None):
        tn,fp,fn,tp=confusion_matrix([r['target'] for r in selected],[r['predicted'] for r in selected],labels=[0,1]).ravel().tolist() if selected else [0]*4
        n=len(selected); groups=len({r['group_id'] for r in selected})
        assert entry['counts']==dict(n=n,groups=groups,tn=tn,fp=fp,fn=fn,tp=tp,departures=tp+fn,stays=tn+fp,alerts=tp+fp)
        assert entry['interpretable']==(n>=30 and groups>=10)
        expected={'recall':(tp,tp+fn),'precision':(tp,tp+fp),'fpr':(fp,fp+tn),'alert_rate':(tp+fp,n)}
        assert set(entry['rates'])==set(expected), 'Taux manquants ou inattendus'
        for key,(num,den) in expected.items():
            value=num/den if den else None
            rate=dict(numerator=num,denominator=den,value=value,small_denominator=den<30)
            if reference is not None:
                rate['gap_points']=100*(value-reference[key]['value']) if entry['interpretable'] and value is not None else None
            assert entry['rates'][key]==rate, f'Taux ou écart incorrect : {key}'
    check_summary(audit['global_result'],rows)
    for field,entries in audit['dimensions'].items():
        labels=set(bounds)|{'Non renseigné'} if field=='Age' else {str(source[r['EmployeeID']][field]) for r in rows if source[r['EmployeeID']][field] is not None}|{'Non renseigné'}
        assert len(entries)==len(labels) and {e['label'] for e in entries}==labels, 'Modalités manquantes ou dupliquées'
        for entry in entries:
            label=entry['label']; selected=[]
            for row in rows:
                value=source[row['EmployeeID']][field]
                match=(value is None) if label=='Non renseigné' else ((value is not None and bounds[label][0]<=value<bounds[label][1]) if field=='Age' else value==label)
                if match:selected.append(row)
            check_summary(entry,selected,audit['global_result']['rates'])
        assert sum(e['counts']['n'] for e in entries)==882
    print('Trois dimensions : matrices indépendantes, dénominateurs, cas vides et empreintes conformes.')

if __name__=='__main__':main()
