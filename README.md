# Banking Analytics Dashboard

A professional, GitHub-ready repo for a **Banking Analytics** project combining:
- Exploratory data analysis (Jupyter)
- A Power BI dashboard
- Polished business deliverables (report & slides)
- Clean data layout with raw/processed separation
- Reproducible Python environment

## Project Structure
```
banking-analytics-dashboard/
├─ data/
│  ├─ raw/                # Immutable source data (CSV/XLSX)
│  └─ processed/          # Outputs from notebooks/scripts (gitignored)
├─ dashboards/            # Power BI files (tracked with Git LFS)
├─ docs/
│  └─ assets/             # Screenshots & diagrams
├─ notebooks/             # EDA and analysis notebooks
├─ reports/               # Word & PPT deliverables
├─ src/                   # Reusable Python code (ETL, utils)
└─ .github/workflows/     # CI tasks (linting, nb checks, etc.)
```

## Quickstart
```bash
# 1) Create/activate environment (pip)
python -m venv .venv
# Windows:
# .venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

# 2) Install deps
pip install -r requirements.txt

# 3) Launch notebooks
jupyter lab
```

> **Data note:** raw data is kept in `data/raw/`. Place any sensitive or private files in
`data/private/` and add to `.gitignore` (not committed). This repo contains sample CSVs only.

## Power BI
Open `dashboards/Banking_Dashboard.pbix`. Screenshots live in `docs/assets/`.

## Reports
See `reports/Banking_Report.docx` and `reports/Banking_Dashboard_Presentation.pptx`.

## License
MIT (see `LICENSE`).


## Documentation
- Data Dictionary: [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md)
- Power BI guide: [`docs/POWER_BI_README.md`](docs/POWER_BI_README.md)



## Run the Project

### Option A — Conda (recommended)
```bash
conda env create -f environment.yml
conda activate banking-analytics
jupyter lab  # optional
```

### Option B — pip
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

### Launch the Streamlit mini app
```bash
# from repo root
streamlit run app/streamlit_app.py
```
This app:
- Loads `data/raw/banking.csv` (or lets you upload a CSV)
- Shows a head preview
- Computes simple KPIs (sums over numeric columns)
- Draws a quick bar/line chart

### Power BI
Open `dashboards/Banking_Dashboard.pbix` in Power BI Desktop and repoint sources to `data/raw/` if needed.

