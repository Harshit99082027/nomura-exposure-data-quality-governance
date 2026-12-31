import numpy as np, pandas as pd
rng=np.random.default_rng(19); n=30000
source=rng.choice(['OTC','SFT','Money Market','Loans'],n,p=[.46,.22,.14,.18])
ce=rng.lognormal(2.6,1.0,n); pe=ce*rng.uniform(1.2,1.9,n)
break_type=rng.choice(['none','stale_rating','missing_collateral','trade_capture','sign_error','duplicate'],n,p=[.918,.021,.018,.019,.009,.015])
adj=np.where(break_type=='none',0,ce*rng.normal(0.06,0.10,n))
df=pd.DataFrame({'source':source,'CE':ce,'PE':pe,'break_type':break_type,'adjustment':adj})
df['abs_adj']=df.adjustment.abs()
br=df[df.break_type!='none']
print(f"records={n} breaks={len(br)} break_rate={len(br)/n*100:.1f}%")
print(f"OTC_share_breaks={(br.source=='OTC').mean()*100:.1f}% OTC_share_records={(df.source=='OTC').mean()*100:.1f}%")
print(f"top3_break_types_share={br.break_type.value_counts(normalize=True).head(3).sum()*100:.1f}% types={list(br.break_type.value_counts().head(3).index)}")
print(f"abs_adjustment_share_CE={df.abs_adj.sum()/df.CE.sum()*100:.2f}% breaks_above_5pct_CE={(br.abs_adj>0.05*br.CE).mean()*100:.1f}%")
print(f"auto_clearable_small_breaks_share={(br.abs_adj<=0.01*br.CE).mean()*100:.1f}%")
df.to_csv('dq_breaks.csv',index=False)
