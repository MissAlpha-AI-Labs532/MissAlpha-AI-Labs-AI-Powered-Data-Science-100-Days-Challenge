from pathlib import Path
import pandas as pd, sqlite3
R=Path(__file__).resolve().parents[1]; O=R/'reports'; O.mkdir(exist_ok=True); (R/'database').mkdir(exist_ok=True)
c=pd.read_csv(R/'data/data_customers.csv'); t=pd.read_csv(R/'data/data_transactions.csv')
t['transaction_ts']=pd.to_datetime(t.transaction_ts,errors='coerce'); t['amount_inr']=pd.to_numeric(t.amount_inr,errors='coerce')
t=t.dropna(subset=['transaction_id','customer_id','transaction_ts','amount_inr']).drop_duplicates('transaction_id')
t['hour']=t.transaction_ts.dt.hour; t['txn_date']=t.transaction_ts.dt.date
t['high_amount_flag']=t.amount_inr>=100000; t['night_flag']=t.hour.between(0,5)
t['structuring_band_flag']=t.amount_inr.between(8000,9999.99)
t['locations_same_day']=t.groupby(['customer_id','txn_date']).location.transform('nunique')
t['multi_location_flag']=t.locations_same_day>=2
sg=t[t.structuring_band_flag].groupby(['customer_id','txn_date']).size(); sg=sg[sg>=3].index
t['structuring_flag']=[(x,y) in sg for x,y in zip(t.customer_id,t.txn_date)]
flags=['high_amount_flag','night_flag','multi_location_flag','structuring_flag']
t['suspicious_flag']=t[flags].any(axis=1)
k=pd.DataFrame([
['Total Transactions',len(t),'Valid unique transactions'],
['High-Risk %',round(t.suspicious_flag.mean()*100,2),'Transactions with at least one review flag / total transactions × 100'],
['Night Transactions',int(t.night_flag.sum()),'Transactions between 00:00 and 05:59'],
['High-Amount Transactions',int(t.high_amount_flag.sum()),'Transactions >= INR 100,000'],
['Multi-Location Transactions',int(t.multi_location_flag.sum()),'Transactions in same-day customer groups with 2+ locations'],
['Potential Structuring Transactions',int(t.structuring_flag.sum()),'Transactions in same-day groups with 3+ near-threshold amounts']],columns=['KPI','Value','Definition'])
top=t[t.suspicious_flag].groupby('customer_id').agg(suspicious_transactions=('transaction_id','count'),flagged_amount_inr=('amount_inr','sum')).sort_values(['suspicious_transactions','flagged_amount_inr'],ascending=False).head(10).reset_index()
t.to_csv(O/'cleaned_transactions.csv',index=False); k.to_csv(O/'kpi_summary.csv',index=False); top.to_csv(O/'top_10_suspicious_customers.csv',index=False)
with sqlite3.connect(R/'database/banking.db') as db: c.to_sql('customers',db,if_exists='replace',index=False); t.to_sql('transactions',db,if_exists='replace',index=False)
print('Banking analysis complete')
