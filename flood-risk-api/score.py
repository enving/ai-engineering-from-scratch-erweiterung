"""Azure ML Scoring Script - lädt Modell und gibt Predictions."""
import json, joblib, numpy as np
import os

def init():
    global model
    model_path = os.path.join(os.environ["AZUREML_MODEL_DIR"], "flood_model.pkl")
    model = joblib.load(model_path)

def run(raw_data):
    data = json.loads(raw_data)
    plz = data.get("plz")
    niederschlag = data.get("niederschlag", 100)
    topo_steep = data.get("topo_steep", 0.5)
    bebauung = data.get("bebauung", 0.5)
    schaden_hist = data.get("schaden_historisch", 5000000)
    
    X = [[niederschlag, topo_steep, bebauung, schaden_hist]]
    schaden = model.predict(X)[0]
    
    if schaden < 1_000_000:
        risk_level, premium = "Low", "-10%"
    elif schaden < 10_000_000:
        risk_level, premium = "Medium", "+15%"
    else:
        risk_level, premium = "High", "+25%"
    
    tips = {"Low": ["Regenrinne reinigen"], "Medium": ["Kellerabdichtung"], "High": ["Deich verstärken"]}
    
    return {"plz": plz, "risk_level": risk_level, "expected_damage_eur": int(schaden), "premium_adjustment": premium, "prevention_tips": tips[risk_level]}