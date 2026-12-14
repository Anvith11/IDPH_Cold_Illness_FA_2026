"""Validate the packaged evidence. Full model refits are deliberately not run.

Run from any directory: python scripts/validate_handoff.py [--private]
"""
from pathlib import Path
import argparse,ast,hashlib,json
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
REGIONS=['Champaign','Marion','Metro East','Peoria','Rockford','Westchester']
KEYS=['date_clean','idph_region']
PANEL_SHA='95468705665858811451378a13e886542cb24bc5447efb097ba0c3c14156fe27'
checks=[]

def check(condition,message):
    if not bool(condition):raise AssertionError(message)
    checks.append(message)

def reconstructed(g):
    y=g.actual.to_numpy(float);err=g.predicted.to_numpy(float)-y
    denominator=np.sum((y-y.mean())**2)
    return {'rows_scored':len(g),'MAE':np.mean(abs(err)),
            'RMSE':np.sqrt(np.mean(err**2)),'mean_error':np.mean(err),
            'R2':np.nan if denominator==0 else 1-np.sum(err**2)/denominator}

def verify_scores(pred,scores,groups):
    for row in scores.to_dict('records'):
        g=pred
        for field in groups:g=g[g[field].eq(row[field])]
        if row['idph_region']!='POOLED':g=g[g.idph_region.eq(row['idph_region'])]
        check(not g.empty,f"Nonempty score cohort: {tuple(row[k] for k in groups)}, {row['idph_region']}")
        for name,value in reconstructed(g).items():
            check(np.isclose(value,row[name],rtol=1e-9,atol=1e-9,equal_nan=True),
                  f"Reconstructed {name}: {tuple(row[k] for k in groups)}, {row['idph_region']}")

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--private',action='store_true');args=parser.parse_args()
    notebooks=list((ROOT/'analysis_2_cold_season/notebooks').glob('*.ipynb'))
    check(len(notebooks)==2,'Exactly two supported notebooks')
    for p in notebooks:
        n=json.loads(p.read_text())
        for c in n['cells']:
            if c['cell_type']=='code':
                ast.parse(''.join(c['source']))
                check(not c.get('outputs') and c.get('execution_count') is None,'Notebook source is valid and outputs cleared: '+p.name)
    lookup=pd.read_csv(ROOT/'data/reference/county_to_idph_region_lookup.csv')
    check(len(lookup)==102 and not lookup.fips.duplicated().any(),'Lookup has 102 unique county FIPS')
    check(set(lookup.idph_region)==set(REGIONS),'Lookup contains the six expected regions')
    cp=ROOT/'analysis_2_cold_season/results/controlled'
    scores=pd.read_csv(cp/'tables/controlled_model_scores.csv')
    selected=pd.read_csv(cp/'tables/selected_configurations.csv')
    devscores=pd.read_csv(cp/'tables/development_scores.csv')
    for r in selected.itertuples():
        rank=devscores[devscores.model.eq(r.model)].groupby('candidate').macro_region_MAE.mean().sort_values()
        check(int(rank.index[0])==r.candidate,'Development candidate selection: '+r.model)
        check(np.isclose(rank.loc[r.candidate],r.macro_region_MAE),'Development selection score: '+r.model)
    r=pd.read_csv(ROOT/'analysis_1_weather/results/R_model_year_results.csv')
    check(len(r)==36 and not r.duplicated(['test_year','model','feature_set']).any(),'R summary has 36 unique model-period-feature rows')
    for _,g in r.groupby(['test_year','model']):
        if 'no weather' in set(g.feature_set):
            a=g.set_index('feature_set')
            check(a.loc['weather','MAE']<a.loc['no weather','MAE'],'Weather improves the supplied R summary pair')
    if args.private:
        private=ROOT/'data/private'
        path=private/'panels/idph_regional_daily_2017_2026.csv'
        panel=pd.read_csv(path,parse_dates=['date_clean'])
        check(hashlib.sha256(path.read_bytes()).hexdigest()==PANEL_SHA,'Complete panel hash matches fitted-run metadata')
        check(not panel.duplicated(KEYS).any(),'Panel region-date keys unique')
        ev=panel[panel.date_clean.between('2025-10-01','2026-03-31')]
        expected=pd.MultiIndex.from_product([pd.date_range('2025-10-01','2026-03-31'),REGIONS],names=KEYS)
        check(len(ev)==1092 and len(expected.difference(pd.MultiIndex.from_frame(ev[KEYS])))==0,'Complete 1,092-row main season')
        fields=[c for c in panel if c not in KEYS]
        check(np.isfinite(ev[fields].to_numpy(float)).all(),'Main season has finite targets and weather')
        pred=pd.read_csv(private/'results/controlled/tables/controlled_model_predictions.csv',parse_dates=['date_clean'])
        check(not pred.duplicated(['model','architecture']+KEYS).any(),'Controlled prediction keys unique')
        reference=pred[KEYS+['actual']].drop_duplicates()
        actual=ev.merge(reference,on=KEYS,validate='one_to_one')
        check(len(actual)==1092 and np.array_equal(actual.cold_illness_visits,actual.actual),'Panel targets match controlled saved outcomes')
        for (_,scope),g in pred.groupby(['model','architecture']):
            check(len(g)==(182 if scope=='Westchester only' else 1092),'Matched scope cohort: '+scope)
        verify_scores(pred,scores,['model','architecture'])
        peaks=pred[pred.actual.ge(pred.peak_threshold)]
        verify_scores(peaks,pd.read_csv(cp/'tables/controlled_peak_scores.csv'),['model','architecture'])
        dp=pd.read_csv(private/'results/controlled/tables/development_predictions.csv')
        for key,g in dp.groupby(['model','candidate','fold']):
            row=devscores[(devscores.model==key[0])&(devscores.candidate==key[1])&(devscores.fold==key[2])].iloc[0]
            for name,value in reconstructed(g).items():check(np.isclose(value,row[name],equal_nan=True),'Development metric: '+str(key)+' '+name)
        base=pd.read_csv(private/'results/baselines/new_shared_model_predictions.csv')
        verify_scores(base,pd.read_csv(ROOT/'analysis_2_cold_season/results/baselines/new_shared_model_scores.csv'),['model','feature_set'])
    print(json.dumps({'status':'passed','checks_passed':len(checks),'private_checked':args.private,
        'scope':'Static notebook validation and saved evidence reconstruction; no full model refits.'},indent=2))

if __name__=='__main__':main()
