"""FastAPI Server: Hochwasserrisiko-Scoring API."""
from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import model, os

app = FastAPI(title="Flood Risk API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"])

@app.get("/")
def read_root():
    return {"status": "ok", "docs": "/docs"}

@app.get("/risk-score/plz")
def risk_score_plz(plz: str = Query(...), niederschlag: int = Query(None)):
    plz_data = model.get_plz_data(plz)
    if not plz_data:
        raise HTTPException(status_code=404, detail=f"PLZ {plz} nicht gefunden")
    
    if niederschlag is None:
        niederschlag = plz_data["niederschlag_mm"]
    
    result = model.predict_risk(
        niederschlag=niederschlag,
        topo_steep=plz_data["topo_steep"],
        bebauung=plz_data["bebauung_p"],
        schaden_historisch=plz_data["schaden_historisch_eur"]
    )
    return {"plz": plz, **result}

@app.get("/bulk-risk")
def bulk_risk(plz_list: str = Query(...)):
    plzs = plz_list.split(",")
    results = []
    for plz in plzs:
        plz = plz.strip()
        try:
            data = model.get_plz_data(plz)
            if data:
                result = model.predict_risk(
                    niederschlag=data["niederschlag_mm"],
                    topo_steep=data["topo_steep"],
                    bebauung=data["bebauung_p"],
                    schaden_historisch=data["schaden_historisch_eur"]
                )
                results.append({"plz": plz, **result})
        except Exception:
            results.append({"plz": plz, "error": "nicht gefunden"})
    return results

@app.post("/retrain")
def retrain():
    try:
        model.train_model()
        return {"status": "retrained", "message": "Modell neu trainiert"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    if not os.path.exists("models/flood_model.json"):
        print("⚠️ Modell nicht gefunden. Bitte: python model.py")
    uvicorn.run(app, host="0.0.0.0", port=8000)