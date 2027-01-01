import os
import duckdb

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB_PATH = os.path.join(BASE_DIR, "tanzania_public_data.duckdb")
SQL_DIR = os.path.join(BASE_DIR, "sql")
OUT_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(OUT_DIR, exist_ok=True)

con = duckdb.connect(DB_PATH)

for fname in sorted(os.listdir(SQL_DIR)):
    if fname.endswith(".sql"):
        path = os.path.join(SQL_DIR, fname)
        print("Running", fname)
        with open(path) as f:
            con.execute(f.read())

# Export small summaries
for view in ["district_cholera_summary", "roads_priority_summary"]:
    try:
        df = con.execute(f"SELECT * FROM {view}").fetchdf()
        out_path = os.path.join(OUT_DIR, f"{view}.csv")
        df.to_csv(out_path, index=False)
        print(f"Exported {view} -> {out_path} ({len(df)} rows)")
    except Exception as e:
        print(f"Could not export {view}:", e)

con.close()
