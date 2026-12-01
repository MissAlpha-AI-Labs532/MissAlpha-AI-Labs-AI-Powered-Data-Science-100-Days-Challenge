# Banking Financial Crime Analytics
Synthetic source data is in `data/`; schema and four mandatory SQL queries are in `sql/`; Python cleaning and KPI pipeline is `src/analysis.py`; outputs are in `reports/`; dashboard plan is in `dashboard/`.
## Run in VS Code (Windows)
1. Open this folder in VS Code and open Terminal.
2. `py -m venv .venv`
3. `.venv\Scripts\activate`
4. `pip install -r requirements.txt`
5. `python src/analysis.py`
6. Review `reports/` and `database/banking.db`.
Run `sql/01_schema.sql` before `sql/02_analysis_queries.sql` in DB Browser for SQLite or a SQLite extension.
## KPIs
High-Risk % = transactions with one or more review flags / valid transactions × 100. Night Transactions = count between 00:00 and 05:59. Top 10 = customers ranked by flagged transaction count, then flagged value.
**Thresholds are illustrative. Dataset is synthetic; flags are not proof of crime.**
