from pathlib import Path
import argparse, sqlite3, json
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parent
KEY=['date','region','type']
FIELDS=KEY+['average_price','total_volume']
RENAME={'Date':'date','AveragePrice':'average_price','Total Volume':'total_volume'}
def normalize(frame, source):
    f=frame.rename(columns=RENAME).copy()
    f['date']=pd.to_datetime(f.date,unit='ms' if pd.api.types.is_numeric_dtype(f.date) else None,errors='raise').dt.strftime('%Y-%m-%d')
    for col in ['average_price','total_volume']:
        f[col]=pd.to_numeric(f[col],errors='raise')
    if f[FIELDS].isna().any().any() or not np.isfinite(f[['average_price','total_volume']]).all().all() or (f[['average_price','total_volume']]<0).any().any() or f.duplicated(KEY).any():
        raise ValueError(f'Invalid or duplicate records: {source}')
    f['source']=source
    return f

def reconcile(a,b):
    m=a.merge(b,on=KEY,how='outer',suffixes=('_input','_reference'),indicator=True,validate='one_to_one')
    m['match']=(m['_merge']=='both') & np.isclose(m.average_price_input,m.average_price_reference,rtol=0,atol=1e-8) & np.isclose(m.total_volume_input,m.total_volume_reference,rtol=0,atol=1e-6)
    return m

def run(data,output):
    output.mkdir(parents=True,exist_ok=True)
    primary=normalize(pd.read_csv(data/'avocado.csv').drop(columns=['Unnamed: 0']), 'avocado.csv')
    primary=primary.rename(columns={'4046':'plu_4046','4225':'plu_4225','4770':'plu_4770','Total Bags':'total_bags','Small Bags':'small_bags','Large Bags':'large_bags','XLarge Bags':'xlarge_bags'})
    secondary=pd.concat([normalize(pd.read_json(data/'avocado_secondary_NY.json',lines=True,convert_dates=False),'avocado_secondary_NY.json'),normalize(pd.read_excel(data/'avocado_secondary_SF.xlsx'),'avocado_secondary_SF.xlsx')],ignore_index=True)
    with sqlite3.connect(data/'avocado_secondary_ALL.db') as c:
        ref=normalize(pd.read_sql_query('SELECT * FROM avocado_all',c),'avocado_secondary_ALL.db')
    report=reconcile(secondary,ref); report.to_csv(output/'reconciliation.csv',index=False)
    if not report.match.all(): raise ValueError('Reconciliation failed; see report')
    with sqlite3.connect(output/'retail.db') as c:
        c.executescript((ROOT/'sql/schema.sql').read_text())
        for table,frame in [('primary_prices',primary),('secondary_prices',secondary)]:
            c.execute(f'DELETE FROM {table}'); frame.to_sql(table,c,if_exists='append',index=False)
    means=primary.groupby('type').average_price.mean()
    stats={'primary_rows':len(primary),'regions':primary.region.nunique(),'secondary_rows':len(secondary),'matched':int(report.match.sum()),'primary_secondary_key_overlap':len(primary.merge(secondary,on=KEY)),'mean_prices':means.to_dict(),'organic_premium_pct':float((means['organic']/means['conventional']-1)*100)}
    (output/'quality.json').write_text(json.dumps(stats,indent=2)); print(json.dumps(stats,indent=2)); return primary,stats
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path,default=ROOT/'data');p.add_argument('--output',type=Path,default=ROOT/'output');a=p.parse_args();run(a.data,a.output)
