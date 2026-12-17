from pathlib import Path
import argparse,sqlite3
import pandas as pd
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
def charts(db,out):
    out.mkdir(parents=True,exist_ok=True)
    with sqlite3.connect(db) as c: f=pd.read_sql_query('SELECT * FROM primary_prices',c)
    f.date=pd.to_datetime(f.date)
    def save(ax,name,title,y):
        ax.set(title=title,ylabel=y);ax.spines[['top','right']].set_visible(False);ax.figure.tight_layout();ax.figure.savefig(out/name,dpi=160);plt.close(ax.figure)
    save(f.groupby([f.date.dt.to_period('M'),'type']).average_price.mean().unstack().plot(figsize=(10,4),color=['#365DA8','#70283F']), 'monthly_prices.png','Monthly mean recorded prices','USD')
    save(f.groupby('type').average_price.mean().plot.bar(color=['#365DA8','#70283F'],rot=0), 'product_types.png','Mean price by product type','USD')
    save(f.groupby('region').average_price.mean().nlargest(10).sort_values().plot.barh(figsize=(8,5),color='#365DA8'),'regional_prices.png','Ten highest regional mean prices','Region')
    save(f.groupby([f.date.dt.month,'type']).average_price.mean().unstack().plot(marker='o',color=['#365DA8','#70283F']), 'seasonality.png','Mean price by calendar month (pooled years)','USD')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--db',type=Path,default=ROOT/'output/retail.db');p.add_argument('--out',type=Path,default=ROOT/'visualizations');a=p.parse_args();charts(a.db,a.out)
