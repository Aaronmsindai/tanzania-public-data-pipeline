import os
import pandas as pd
import duckdb
import streamlit as st

st.set_page_config(page_title="Tanzania Public Data Pipeline", layout="wide")
st.title("Tanzania Public Data Pipeline — Quality Scorecard")

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB_PATH = os.path.join(BASE_DIR, "tanzania_public_data.duckdb")
OUT_DIR = os.path.join(BASE_DIR, "outputs")

con = duckdb.connect(DB_PATH, read_only=True)

# Overview metrics
st.subheader("Dataset Overview")
c1, c2, c3 = st.columns(3)

cholera_n = con.execute("SELECT COUNT(*) FROM raw_cholera").fetchone()[0]
roads_n = con.execute("SELECT COUNT(*) FROM raw_roads").fetchone()[0]
cholera_pos = con.execute("SELECT SUM(cholera_positive) FROM stg_cholera").fetchone()[0]

c1.metric("Cholera records", f"{cholera_n:,}")
c2.metric("Positive cholera cases", f"{cholera_pos:,}")
c3.metric("Top-200 road segments", f"{roads_n:,}")

# Missingness summary (cholera)
st.subheader("Missing Values — raw_cholera")
missing_df = con.execute("""
    SELECT column_name,
           COUNT(*) - COUNT(column_name) AS null_count
    FROM information_schema.columns
    WHERE table_name = 'raw_cholera'
    LIMIT 1
""").fetchdf()

# Simpler: use pandas from DuckDB
cholera_df = con.execute("SELECT * FROM raw_cholera").fetchdf()
miss = cholera_df.isna().sum().reset_index()
miss.columns = ["column", "missing_count"]
miss["missing_pct"] = (miss["missing_count"] / len(cholera_df) * 100).round(2)
st.dataframe(miss.sort_values("missing_pct", ascending=False), use_container_width=True)

# District cholera summary
st.subheader("District Cholera Summary")
dist_df = con.execute("SELECT * FROM district_cholera_summary").fetchdf()
st.dataframe(dist_df, use_container_width=True)

# Roads priority summary
st.subheader("Roads Priority Summary")
roads_df = con.execute("SELECT * FROM roads_priority_summary").fetchdf()
st.dataframe(roads_df, use_container_width=True)

con.close()
