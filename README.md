# Tanzania Public Data Pipeline

A reproducible SQL + DuckDB data engineering pipeline combining:
1. **CholeraClima-TZ** (Dar es Salaam cholera surveillance)
2. **Tanzania Rural Road Priority** top-200 segments

## Features
- Ingestion scripts (`src/ingest.py`)
- Staging and summary SQL models (`sql/`)
- Pipeline runner exporting summaries (`src/run_pipeline.py`)
- Data quality tests with `pytest` (`tests/test_pipeline.py`)
- Streamlit data quality scorecard (`app/streamlit_app.py`)

## Run Locally
    pip install -r requirements.txt
    python src/ingest.py
    python src/run_pipeline.py
    pytest tests/ -v
    streamlit run app/streamlit_app.py

## Data Sources
- CholeraClima-TZ (Zenodo, Leo, Judith, 2026)
- Tanzania Rural Road Priority outputs (HOT OSM via HDX)
