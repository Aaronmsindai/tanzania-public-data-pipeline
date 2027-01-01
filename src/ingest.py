import os
import duckdb
import pandas as pd

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_RAW = os.path.join(BASE_DIR, "data", "raw")
DATA_PROC = os.path.join(BASE_DIR, "data", "processed")
DB_PATH = os.path.join(BASE_DIR, "tanzania_public_data.duckdb")

os.makedirs(DATA_RAW, exist_ok=True)
os.makedirs(DATA_PROC, exist_ok=True)

# Local source files (adjust paths if needed)
CHOLERA_CSV = os.path.expanduser("~/cholera-early-warning-tz/data/raw/CholeraClima-TZ.csv")
ROADS_CSV = os.path.expanduser("~/projects/tanzania-rural-road-priority/outputs/top_200_priority_roads.csv")

con = duckdb.connect(DB_PATH)

# Load cholera
if os.path.exists(CHOLERA_CSV):
    df_cholera = pd.read_csv(CHOLERA_CSV)
    df_cholera.columns = [c.strip().lower() for c in df_cholera.columns]
    con.execute("CREATE OR REPLACE TABLE raw_cholera AS SELECT * FROM df_cholera")
    print("Loaded raw_cholera:", len(df_cholera), "rows")
else:
    print("WARNING: cholera file not found at", CHOLERA_CSV)

# Load roads
if os.path.exists(ROADS_CSV):
    df_roads = pd.read_csv(ROADS_CSV)
    df_roads.columns = [c.strip().lower() for c in df_roads.columns]
    con.execute("CREATE OR REPLACE TABLE raw_roads AS SELECT * FROM df_roads")
    print("Loaded raw_roads:", len(df_roads), "rows")
else:
    print("WARNING: roads file not found at", ROADS_CSV)

con.close()
print("DuckDB written to:", DB_PATH)
