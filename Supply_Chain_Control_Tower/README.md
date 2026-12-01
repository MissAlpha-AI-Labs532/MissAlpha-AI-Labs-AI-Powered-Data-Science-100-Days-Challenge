# Supply Chain Control Tower
Data model: Suppliers → Orders; SKU connects Orders and Inventory. Synthetic source data in `data/`; SQL schema and queries in `sql/`; Python cleaning/KPI pipeline in `src/analysis.py`; outputs in `reports/`; Power BI plan in `dashboard/`.
## Run in VS Code (Windows)
`py -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt` → `python src/analysis.py`.
Execute schema then query scripts in DB Browser for SQLite or a VS Code SQLite extension.
## KPI definitions
OTD % = delivered on/before promised date / delivered orders × 100. Average Lead Time = mean(delivery date − order date), days. Stockout Rate = zero-on-hand inventory records / all inventory records × 100.
**All datasets are synthetic for learning and demonstration.**
