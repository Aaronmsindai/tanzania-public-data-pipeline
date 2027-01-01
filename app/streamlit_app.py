import os
import pandas as pd
import duckdb
import streamlit as st

st.set_page_config(page_title="Tanzania Public Data Pipeline", layout="wide")
st.title("Tanzania Public Data Pipeline — Quality Scorecard")

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB_PATH = os.path.join(BASE_DIR, "tanzania_public_data.duckdb")
OUT_DIR = os.path.join(BASE_DIR, "outputs")

st.subheader("Pipeline Summary Outputs")

# Load committed summary CSVs (always available on Streamlit Cloud)
cholera_summary_path = os.path.join(OUT_DIR, "district_cholera_summary.csv")
roads_summary_path = os.path.join(OUT_DIR, "roads_priority_summary.csv")

if os.path.exists(cholera_summary_path):
    df_cholera = pd.read_csv(cholera_summary_path)
    st.markdown("### District Cholera Summary")
    st.dataframe(df_cholera, use_container_width=True)
    st.metric("Districts in cholera summary", f"{len(df_cholera):,}")
else:
    st.warning("district_cholera_summary.csv not found in outputs/.")

if os.path.exists(roads_summary_path):
    df_roads = pd.read_csv(roads_summary_path)
    st.markdown("### Roads Priority Summary")
    st.dataframe(df_roads, use_container_width=True)
    st.metric("Districts in roads summary", f"{len(df_roads):,}")
else:
    st.warning("roads_priority_summary.csv not found in outputs/.")

# Optional: if DuckDB exists (local run), show missingness for raw_cholera
if os.path.exists(DB_PATH):
    try:
        con = duckdb.connect(DB_PATH, read_only=True)
        st.markdown("### Raw Cholera Missingness (Local DuckDB)")
        df = con.execute("SELECT * FROM raw_cholera").fetchdf()
        miss = df.isna().sum().reset_index()
        miss.columns = ["column", "missing_count"]
        miss["missing_pct"] = (miss["missing_count"] / len(df) * 100).round(2)
        st.dataframe(miss.sort_values("missing_pct", ascending=False), use_container_width=True)
        con.close()
    except Exception as e:
        st.info("DuckDB file exists but could not be read in cloud environment.")
else:
    st.info("Local DuckDB file not found (expected on Streamlit Cloud). Showing committed summary outputs above.")
