"""ML-Modell: XGBoost Regressor + Risiko-Klassifikation."""
import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib, os

MODEL_PATH = "models/flood_model.json"
DATA_PATH = "data/flood_data.csv"

def train_model():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Bitte data_gen.py ausführen → {DATA_PATH}")
    
    df = pd.read_csv(DATA_PATH)
    X = df[["niederschlag_mm", "topo_steep", "bebauung_p", "schaden_historisch_eur"]]
    y = df["schaden_historisch_eur"]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = xgb.XGBRegressor(
        n_estimators=200,
        max_depth=6,
        learning_rate=0.1,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    rmse = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"📊 MAE: {rmse:,.0f} € | R²: {r2:.3f}")
    
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"✅ Modell gespeichert → {MODEL_PATH}")
    return model, rmse, r2

def predict_risk(niederschlag, topo_steep, bebauung, schaden_historisch):
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Bitte train_model() aufrufen → {MODEL_PATH}")
    
    model = joblib.load(MODEL_PATH)
    X = [[niederschlag, topo_steep, bebauung, schaden_historisch]]
    schaden = model.predict(X)[0]
    
    if schaden < 1_000_000:
        risk_level, premium = "Low", "-10%"
    elif schaden < 10_000_000:
        risk_level, premium = "Medium", "+15%"
    else:
        risk_level, premium = "High", "+25%"
    
    tips = {
        "Low": ["Regenrinne reinigen", "Fallrohre prüfen"],
        "Medium": ["Kellerabdichtung", "Sicherungsbox installieren"],
        "High": ["Deich verstärken", "Evakuierungsplan erstellen"]
    }
    
    return {
        "risk_level": risk_level,
        "expected_damage_eur": int(schaden),
        "premium_adjustment": premium,
        "prevention_tips": tips[risk_level]
    }

def get_plz_data(plz):
    df = pd.read_csv(DATA_PATH)
    match = df[df["plz"] == plz]
    if match.empty:
        return None
    return match.iloc[0].to_dict()

if __name__ == "__main__":
    train_model()