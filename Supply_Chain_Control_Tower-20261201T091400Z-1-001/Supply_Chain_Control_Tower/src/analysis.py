from pathlib import Path
import pandas as pd, sqlite3
R=Path(__file__).resolve().parents[1]; O=R/'reports'; O.mkdir(exist_ok=True); (R/'database').mkdir(exist_ok=True)
s=pd.read_csv(R/'data/data_suppliers.csv'); o=pd.read_csv(R/'data/data_orders.csv'); i=pd.read_csv(R/'data/data_inventory.csv')
for x in ['order_date','promised_date','delivered_date']: o[x]=pd.to_datetime(o[x],errors='coerce')
o=o.dropna(subset=['order_id','supplier_id','order_date','promised_date','delivered_date']).drop_duplicates('order_id')
o['lead_time_days']=(o.delivered_date-o.order_date).dt.days; o['on_time_flag']=o.delivered_date<=o.promised_date
k=pd.DataFrame([['On-Time Delivery (%)',round(o.on_time_flag.mean()*100,2),'Delivered on/before promised date / delivered orders × 100'],['Average Lead Time (days)',round(o.lead_time_days.mean(),2),'Mean delivered date minus order date'],['Stockout Rate (%)',round(i.stockout_flag.mean()*100,2),'Zero-on-hand inventory records / total inventory records × 100']],columns=['KPI','Value','Definition'])
perf=o.groupby('supplier_id').agg(delivered_orders=('order_id','count'),on_time_delivery_pct=('on_time_flag',lambda x:round(x.mean()*100,2)),avg_lead_time_days=('lead_time_days','mean')).reset_index().sort_values('on_time_delivery_pct')
o.to_csv(O/'cleaned_orders.csv',index=False); i.to_csv(O/'cleaned_inventory.csv',index=False); k.to_csv(O/'kpi_summary.csv',index=False)
perf.to_csv(O/'supplier_performance.csv',index=False); i[(i.stockout_flag==1)|(i.on_hand_qty<i.reorder_point)].to_csv(O/'reorder_and_stockout_alerts.csv',index=False)
with sqlite3.connect(R/'database/supply_chain.db') as db: s.to_sql('suppliers',db,if_exists='replace',index=False); o.to_sql('orders',db,if_exists='replace',index=False); i.to_sql('inventory',db,if_exists='replace',index=False)
print('Supply chain analysis complete')
