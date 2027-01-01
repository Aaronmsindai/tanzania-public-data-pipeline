import os
import duckdb

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB_PATH = os.path.join(BASE_DIR, "tanzania_public_data.duckdb")

def test_cholera_row_count():
    con = duckdb.connect(DB_PATH, read_only=True)
    n = con.execute("SELECT COUNT(*) FROM raw_cholera").fetchone()[0]
    con.close()
    assert n > 1000

def test_cholera_target_binary():
    con = duckdb.connect(DB_PATH, read_only=True)
    vals = con.execute("SELECT DISTINCT cholera_positive FROM stg_cholera").fetchall()
    con.close()
    assert set(v[0] for v in vals).issubset({0, 1})

def test_roads_scores_in_range():
    con = duckdb.connect(DB_PATH, read_only=True)
    bad = con.execute(
        "SELECT COUNT(*) FROM raw_roads WHERE priority_score < 0 OR priority_score > 1"
    ).fetchone()[0]
    con.close()
    assert bad == 0
