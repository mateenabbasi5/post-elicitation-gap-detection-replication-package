#!/usr/bin/env python3
"""
Reproduce the quantitative results of the GIM multi-model benchmark using the original scoring records and expert assessment data.

Requires Python 3.9 or newer. No external libraries or LLM API access are required.

Use --help to view the available command-line options.
"""

import argparse
import csv
import hashlib
from collections import Counter
from pathlib import Path

MODELS = {'ChatGPT':'01_ChatGPT_5.4','Claude':'02_Claude_Sonnet_5.5','Gemini':'03_Gemini_3.1_Pro'}
SCENARIOS = [f'S{i}' for i in range(1,6)]
TYPES = [f'G{i}' for i in range(1,7)]
EXPERT = '05_Retrospective_Expert_Assessment'
ANALYSIS = '06_Cross_Model_Analysis'

def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def write_csv(path, rows):
    if not rows:
        raise ValueError(f'No rows for {path}')
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader(); w.writerows(rows)

def normalized(path):
    return [{k.strip().replace(' ','_').replace('/','_'): v.strip() for k,v in row.items()} for row in read_csv(path)]

def ratio(n,d):
    return round(n/d, 9) if d else 0.0

def detection(rows, gold_count):
    tp = sum(r['TP_FP']=='TP' for r in rows)
    fp = sum(r['TP_FP']=='FP' for r in rows)
    fn = gold_count-tp
    assert fn >= 0 and tp+fp == len(rows)
    return dict(Gold_Gaps=gold_count,Predictions=len(rows),TP=tp,FP=fp,FN=fn,
                Precision=ratio(tp,tp+fp),Precision_Defined=int(tp+fp>0),Recall=ratio(tp,gold_count),F1=ratio(2*tp,2*tp+fp+fn))

def grounding(rows):
    labels=Counter(r['Grounding_Quality'] for r in rows)
    assert set(labels)<= {'Fully grounded','Partially grounded','Unsupported'}, labels
    return dict(Fully_Grounded=labels['Fully grounded'],Partially_Grounded=labels['Partially grounded'],Unsupported=labels['Unsupported'],EG=ratio(labels['Fully grounded'],len(rows)))

def agreement(rows, criterion):
    pairs=[(r[f'Reviewer_A_{criterion}'],r[f'Reviewer_B_{criterion}']) for r in rows]
    pairs=[(a,b) for a,b in pairs if a and b]
    n=len(pairs); agree=sum(a==b for a,b in pairs)
    if not n:
        return dict(Criterion=criterion,Paired_Ratings=0,Identical_Ratings='',Agreement_Percent='',Cohens_Kappa='')
    ca=Counter(a for a,b in pairs); cb=Counter(b for a,b in pairs)
    expected=sum(ca[k]*cb[k] for k in ca)
    kappa=(agree*n-expected)/(n*n-expected) if n*n!=expected else ''
    return dict(Criterion=criterion,Paired_Ratings=n,Identical_Ratings=agree,Agreement_Percent=round(100*agree/n,9),Cohens_Kappa=round(kappa,9) if kappa!='' else '')

def run(root, out):
    gold={}; allrows={}; recovered={}; scenario_rows=[]; category_rows=[]; totals=[]; ground_rows=[]; candidates=[]
    for model,folder in MODELS.items():
        allrows[model]=[]; recovered[model]=set()
        for s in SCENARIOS:
            base=root/folder/s
            g={r['Gold_ID']:r for r in normalized(base/'gold_standard.csv')}
            assert len(g)==8 and all(k.startswith(s+'_') for k in g)
            if model=='ChatGPT': gold.update(g)
            else: assert all(g[k]==gold[k] for k in g), (model,s,'gold differs')
            pred={r['Prediction_ID']:r for r in normalized(base/'prediction_log.csv')}
            rows=normalized(base/'normalization_scoring.csv')
            assert len(rows)==len(pred) and {r['Pred_ID'] for r in rows}==set(pred), (model,s,'prediction ID mismatch')
            hits=set()
            for r in rows:
                p=pred[r['Pred_ID']]; r['Predicted_Type']=p['Predicted_Type']
                assert r['Predicted_Type'] in TYPES
                assert r['TP_FP'] in ('TP','FP')
                if r['TP_FP']=='TP':
                    gid=r['Matched_Gold_ID']; assert gid in g and gid not in hits and g[gid]['Gap_Type']==r['Predicted_Type'], (model,s,r)
                    hits.add(gid)
                if model=='ChatGPT' and s in ('S2','S3') and r['TP_FP']=='FP':
                    candidates.append(dict(Scenario_ID=s,Prediction_ID=r['Pred_ID'],Predicted_Type=r['Predicted_Type'],Description=p['Description'],Evidence=p['Evidence'],Original_Scoring='FP',Grounding_Quality=r['Grounding_Quality'],Normalization_Notes=r['Notes']))
            recovered[model].update(hits); allrows[model].extend(rows)
            scenario_rows.append(dict(Model=model,Scenario=s,**detection(rows,len(g)),**grounding(rows)))
            fnfile=base/'false_negatives.csv'
            assert fnfile.is_file(), (model,s,'FN record missing')
            assert {r['Gold_ID'] for r in normalized(fnfile)} == set(g)-hits, (model,s,'FN record differs')
        rows=allrows[model]
        totals.append(dict(Model=model,**detection(rows,len(gold)),**grounding(rows)))
        ground_rows.append(dict(Model=model,Predictions=len(rows),**grounding(rows)))
        for t in TYPES:
            category_rows.append(dict(Model=model,Gap_Type=t,**detection([r for r in rows if r['Predicted_Type']==t],sum(g['Gap_Type']==t for g in gold.values()))))
    assert len(gold)==40
    recovery=[dict(Gold_ID=k,Original_Gap_Type=g['Gap_Type'],**{m+'_Recovered':int(k in recovered[m]) for m in MODELS},Models_Recovering=sum(k in recovered[m] for m in MODELS)) for k,g in sorted(gold.items())]
    distribution=[]
    for t in TYPES+['Total']:
        c=Counter(r['Models_Recovering'] for r in recovery if t=='Total' or r['Original_Gap_Type']==t)
        distribution.append(dict(Gap_Type=t,Zero_Models=c[0],One_Model=c[1],Two_Models=c[2],Three_Models=c[3]))
    ratings=read_csv(root/EXPERT/'expert_ratings_comparison.csv')
    assert len(ratings)==40 and {r['Gold_ID'] for r in ratings}==set(gold)
    ratings=sorted(ratings,key=lambda r:r['Gold_ID'])
    for r in ratings:
        assert r['Original_Gap_Type']==gold[r['Gold_ID']]['Gap_Type']
        for side in ('A','B'):
            assert r[f'Reviewer_{side}_Validity'] in ('','Yes','Partly','No','Uncertain')
            assert r[f'Reviewer_{side}_Category_Fit'] in ('','Yes','No','Uncertain')
    agreement_rows=[agreement(ratings,c) for c in ('Validity','Category_Fit','Evidence_Sufficiency','Evidence_Accuracy','Distinctness','Realism')]
    joint={r['Gold_ID'] for r in ratings if all(r[f'Reviewer_{side}_{c}']=='Yes' for side in ('A','B') for c in ('Validity','Category_Fit'))}
    joint_rows=[dict(Gap_Type=t,Total_Gaps=sum(t=='Total' or g['Gap_Type']==t for g in gold.values()),Jointly_Accepted_Gaps=sum(t=='Total' or gold[k]['Gap_Type']==t for k in joint)) for t in TYPES+['Total']]
    audit=[dict(Gold_ID=r['Gold_ID'],Original_Gap_Type=r['Original_Gap_Type'],**{f'Reviewer_{s}_{c}':r[f'Reviewer_{s}_{c}'] for c in ('Validity','Category_Fit') for s in ('A','B')},Jointly_Accepted_Both_Criteria=int(r['Gold_ID'] in joint),**{m+'_Recovered':int(r['Gold_ID'] in recovered[m]) for m in MODELS}) for r in ratings]
    subset=[dict(Model=m,Original_Gaps=len(gold),Original_Recovered=len(recovered[m]),Original_Recall=ratio(len(recovered[m]),len(gold)),Subset_Gaps=len(joint),Subset_Recovered=len(joint&recovered[m]),Subset_Recall=ratio(len(joint&recovered[m]),len(joint))) for m in MODELS]
    subset_dist=[dict(Models_Recovering=i,All_Gaps=sum(r['Models_Recovering']==i for r in recovery),Jointly_Accepted_Gaps=sum(r['Models_Recovering']==i and r['Gold_ID'] in joint for r in recovery)) for i in range(4)]
    for name,rows in [('overall_model_performance',totals),('performance_by_gap_type',category_rows),('evidence_grounding_comparison',ground_rows),('cross_scenario_performance',scenario_rows),('gold_gap_recovery',recovery),('gold_gap_recovery_agreement',distribution),('Expert_Review_Recall_Audit',audit),('expert_subset_recall',subset),('subset_recovery_agreement',subset_dist)]: write_csv(out/ANALYSIS/(name+'.csv'),rows)
    scenario_agreement=[dict(Scenario=s,**agreement([r for r in ratings if r['Gold_ID'].startswith(s+'_')],c)) for s in SCENARIOS for c in ('Validity','Category_Fit')]
    rating_counts=[]
    for side in ('A','B'):
        for c in ('Validity','Category_Fit','Evidence_Sufficiency','Evidence_Accuracy','Distinctness','Realism'):
            counts=Counter(r[f'Reviewer_{side}_{c}'] or 'Missing' for r in ratings)
            rating_counts.extend(dict(Reviewer=side,Criterion=c,Rating=k,Count=v) for k,v in sorted(counts.items()))
    for name,rows in [('expert_agreement_metrics',agreement_rows),('joint_acceptance_by_gap_type',joint_rows),('expert_agreement_by_scenario',scenario_agreement),('expert_rating_counts',rating_counts)]: write_csv(out/EXPERT/(name+'.csv'),rows)
    write_csv(out/'04_Post_Hoc_False_Positive_Audit'/'audit_candidate_predictions.csv',candidates)
    print('Model totals:', [(r['Model'],r['TP'],r['FP'],r['FN'],r['EG']) for r in totals])
    print('Expert agreement:',agreement_rows[:2]); print('Joint acceptance:',len(joint));print('Subset recall:',[(r['Model'],r['Subset_Recovered'],r['Subset_Recall']) for r in subset]); print('Computed CSVs:',out)

def verify(root, out):
    """Check distributed model-file digests and deterministic analytical outputs."""
    manifest=read_csv(root/'source_file_manifest.csv')
    if len(manifest)!=180 or len({r['Package_Path'] for r in manifest})!=180:
        raise ValueError('Unexpected source manifest size or duplicate paths')
    for r in manifest:
        path=root/r['Package_Path']
        if hashlib.sha256(path.read_bytes()).hexdigest()!=r['SHA256']:
            raise ValueError(f'Source file checksum mismatch: {path}')
    derived = {
        ANALYSIS: ['overall_model_performance', 'performance_by_gap_type',
                   'evidence_grounding_comparison', 'cross_scenario_performance',
                   'gold_gap_recovery', 'gold_gap_recovery_agreement',
                   'Expert_Review_Recall_Audit', 'expert_subset_recall',
                   'subset_recovery_agreement'],
        EXPERT: ['expert_agreement_metrics', 'joint_acceptance_by_gap_type',
                 'expert_agreement_by_scenario', 'expert_rating_counts'],
        '04_Post_Hoc_False_Positive_Audit': ['audit_candidate_predictions'],
    }
    count=0
    for folder,names in derived.items():
        for name in names:
            rel=Path(folder)/(name+'.csv')
            if (root/rel).read_bytes()!=(out/rel).read_bytes():
                raise ValueError(f'Derived CSV differs from distributed result: {rel}')
            count+=1
    print(f'Verified {len(manifest)} distributed-file SHA-256 digests and {count} regenerated CSVs.')


def output_directory(root, requested):
    """Prevent generated results from overwriting any source directories."""
    out=(requested or root/'reproduced_results').resolve()
    protected=[(root/f).resolve() for f in [*MODELS.values(), EXPERT, ANALYSIS,
                                            '04_Post_Hoc_False_Positive_Audit']]
    if out==root or out in root.parents or any(out==p or p in out.parents or out in p.parents for p in protected):
        raise ValueError('Output directory must not overlap the package root or source directories')
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1],help='Package root containing model folders and expert ratings')
    parser.add_argument('--output',type=Path,default=None,help='Output directory (default: ROOT/reproduced_results; inputs untouched)')
    parser.add_argument('--verify',action='store_true',help='Check distributed-file SHA-256 digests and compare regenerated CSVs with distributed results')
    args=parser.parse_args()
    if not __debug__:
        parser.error('Run Python without -O so consistency checks remain enabled')
    root=args.root.resolve()
    try:
        out=output_directory(root,args.output)
    except ValueError as exc:
        parser.error(str(exc))
    run(root,out)
    if args.verify:
        verify(root,out)
