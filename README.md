# Tanzania Public Data Pipeline
## Live Demo

🔗 **[Open the Streamlit Scorecard](https://tanzania-public-data-pipeline-8cpczyxkz2xrzwhnf39rdm.streamlit.app)**

Reproducible SQL + DuckDB data engineering pipeline and data quality scorecard combining two Tanzanian public-sector datasets:
1. **CholeraClima-TZ** — Dar es Salaam cholera surveillance, geospatial, and meteorological data
2. **Tanzania Rural Road Priority** — Top-200 prioritized rural road segments (Morogoro, HOT OSM)

## Features
- **DuckDB ingestion** (`src/ingest.py`) for fast, zero-infrastructure analytical processing
- **Modular SQL models** (`sql/`):
  - Staging and case normalization for cholera records
  - District-level cholera summary (case counts, positivity rate, climate averages)
  - District-level road priority summary (segments, total km, mean/max priority score)
- **Pipeline runner** (`src/run_pipeline.py`) executing SQL models and exporting summary CSVs
- **Automated data quality tests** (`tests/test_pipeline.py`, `pytest`)
- **Streamlit data quality scorecard** (`app/streamlit_app.py`)
- **GitHub Actions CI** (optional workflow in `.github/workflows/ci.yml`)

## Repository Structure
    tanzania-public-data-pipeline/
    ├── app/
    │   └── streamlit_app.py
    ├── data/
    │   ├── raw/          (ignored; local source CSVs)
    │   └── processed/    (ignored; DuckDB / intermediates)
    ├── outputs/
    │   ├── district_cholera_summary.csv
    │   └── roads_priority_summary.csv
    ├── sql/
    │   ├── 01_staging_cholera.sql
    │   ├── 02_district_cholera_summary.sql
    │   └── 03_roads_priority_summary.sql
    ├── src/
    │   ├── ingest.py
    │   └── run_pipeline.py
    ├── tests/
    │   └── test_pipeline.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Quick Start

    pip install -r requirements.txt
    python src/ingest.py
    python src/run_pipeline.py
    pytest tests/ -v
    streamlit run app/streamlit_app.py

## Data Sources
- **CholeraClima-TZ**: Integrated Cholera Cases, Geospatial and Meteorological Data for Epidemiological Analysis (Zenodo, Leo, Judith, 2026)
- **Tanzania Rural Road Priority**: Roads of Tanzania (Humanitarian OpenStreetMap Team via HDX) processed in `tanzania-rural-road-priority`

## Data Quality Checks
- Cholera row count threshold (`> 1000` records)
- Target column `cholera_positive` restricted to `{0, 1}`
- Road priority scores constrained to `[0, 1]`
- SQL view availability checks (`district_cholera_summary`, `roads_priority_summary`)

## Limitations
- Large raw geospatial and surveillance files are excluded from Git and must be downloaded/placed locally.
- Pipeline assumes local paths for source CSVs; adjust paths in `src/ingest.py` if using different directories.
- Not an official government reporting pipeline; prototype for reproducible public-data analytics.
