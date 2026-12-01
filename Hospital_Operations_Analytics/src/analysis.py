from pathlib import Path
import pandas as pd, sqlite3
R=Path(__file__).resolve().parents[1]; O=R/'reports'; O.mkdir(exist_ok=True); (R/'database').mkdir(exist_ok=True)
p=pd.read_csv(R/'data/data_patients.csv'); d=pd.read_csv(R/'data/data_doctors.csv'); a=pd.read_csv(R/'data/data_admissions.csv')
for x in ['arrival_ts','consultation_ts','discharge_ts']: a[x]=pd.to_datetime(a[x],errors='coerce')
a=a.dropna(subset=['admission_id','patient_id','doctor_id','arrival_ts','consultation_ts','discharge_ts']).drop_duplicates('admission_id')
a['waiting_minutes']=(a.consultation_ts-a.arrival_ts).dt.total_seconds()/60
a['alos_days']=(a.discharge_ts-a.arrival_ts).dt.total_seconds()/86400
snapshot=pd.Timestamp('2026-10-30 12:00:00')
occupied=a[(a.arrival_ts<=snapshot)&(a.discharge_ts>snapshot)].bed_id.nunique()
occ=round(occupied/180*100,2); wait=round(a.waiting_minutes.mean(),2); alos=round(a.alos_days.mean(),2)
# Planning proxy: 30 min per admission against 30 doctors x 8h x 30 days
util=round((len(a)*.5)/(len(d)*8*30)*100,2)
k=pd.DataFrame([['Average Waiting Time (minutes)',wait,'Mean consultation time minus arrival time'],['Bed Occupancy (%)',occ,f'{occupied} distinct beds occupied at {snapshot}; 180-bed capacity'],['ALOS (days)',alos,'Mean discharge time minus arrival time'],['Doctor Utilization (%)',util,'30-minute workload proxy per admission / 30 doctors × 8h × 30 days']],columns=['KPI','Value','Definition'])
a.to_csv(O/'cleaned_admissions.csv',index=False); k.to_csv(O/'kpi_summary.csv',index=False)
a.groupby('admission_type').waiting_minutes.mean().round(2).reset_index(name='avg_wait_minutes').to_csv(O/'waiting_by_admission_type.csv',index=False)
with sqlite3.connect(R/'database/hospital.db') as db: p.to_sql('patients',db,if_exists='replace',index=False); d.to_sql('doctors',db,if_exists='replace',index=False); a.to_sql('admissions',db,if_exists='replace',index=False)
print('Hospital analysis complete')
