import os
import pandas as pd

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(BASE_DIR, "outputs")

def test_cholera_summary_csv_exists_and_valid():
    path = os.path.join(OUT_DIR, "district_cholera_summary.csv")
    assert os.path.exists(path), "district_cholera_summary.csv missing"
    df = pd.read_csv(path)
    assert len(df) > 0
    for col in ["district", "total_cases", "positive_cases", "positivity_rate_pct"]:
        assert col in df.columns

def test_roads_summary_csv_exists_and_valid():
    path = os.path.join(OUT_DIR, "roads_priority_summary.csv")
    assert os.path.exists(path), "roads_priority_summary.csv missing"
    df = pd.read_csv(path)
    assert len(df) > 0
    for col in ["district", "segments", "total_length_km", "mean_priority_score"]:
        assert col in df.columns

def test_roads_scores_in_range():
    path = os.path.join(OUT_DIR, "roads_priority_summary.csv")
    df = pd.read_csv(path)
    assert (df["mean_priority_score"] >= 0).all()
    assert (df["mean_priority_score"] <= 1).all()
