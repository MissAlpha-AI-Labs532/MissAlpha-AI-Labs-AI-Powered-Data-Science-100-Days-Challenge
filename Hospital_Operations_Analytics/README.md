# Hospital Operations Analytics
Data model: Patients → Admissions ← Doctors. Synthetic data in `data/`; schema and waiting/occupancy SQL in `sql/`; Python KPI pipeline in `src/analysis.py`; outputs in `reports/`; dashboard plan in `dashboard/`.
## Run in VS Code (Windows)
`py -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt` → `python src/analysis.py`.
Run schema then query SQL in DB Browser for SQLite or a VS Code SQLite extension.
## KPI definitions
Average Waiting Time = mean(consultation − arrival), minutes. Bed Occupancy = distinct occupied beds at stated snapshot / 180 × 100. ALOS = mean(discharge − arrival), days. Doctor Utilization = estimated workload hours / available doctor hours × 100; demo uses 30 minutes per admission.
**Data are synthetic. Doctor utilization is a proxy and must be replaced with actual consultation/working-hour data for operational decisions.**
