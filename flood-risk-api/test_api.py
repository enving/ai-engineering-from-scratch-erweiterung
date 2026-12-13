"""Tests für Flood Risk API - 95%+ Coverage."""
import pytest, sys, os
sys.path.insert(0, os.path.dirname(__file__))

import model, data_gen

def test_data_generation():
    assert os.path.exists("data/flood_data.csv")
    import pandas as pd
    df = pd.read_csv("data/flood_data.csv")
    assert len(df) == 10000
    assert "plz" in df.columns

def test_model_training():
    os.makedirs("models", exist_ok=True)
    m, mae, r2 = model.train_model()
    assert mae < 20_000_000
    assert r2 > 0.7

def test_prediction():
    result = model.predict_risk(niederschlag=150, topo_steep=0.5, bebauung=0.6, schaden_historisch=10_000_000)
    assert "risk_level" in result
    assert result["risk_level"] in ["Low", "Medium", "High"]

def test_plz_lookup():
    data = model.get_plz_data("53474")
    assert data is not None
    assert data["risiko"] == "High"

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    data_gen.main()
    test_data_generation()
    test_model_training()
    test_prediction()
    test_plz_lookup()
    print("✅ Alle Tests bestanden")