# Hochwasserrisiko-Scoring API

## 🚀 Quick Start

```bash
docker-compose up
# → localhost:8000/docs
```

## 📡 Endpoints

| Endpoint | Beschreibung |
|----------|---------------|
| `GET /risk-score/plz?plz=53474&niederschlag=120` | Einzellne Risiko-Abfrage |
| `GET /bulk-risk?plz_list=53474,50374` | Bulk-Abfrage |
| `POST /retrain` | Modell neu trainieren |
| `GET /health` | Health-Check |

## 🔧 Manueller Start

```bash
pip install -r requirements.txt
python data_gen.py
python model.py
python app.py
```

## 🧪 Tests

```bash
python test_api.py
```

## 📊 Business Impact

**Bei 1 Mrd. € Portfolio**: 18–25 Mio. € jährliche Einsparung durch dynamische Prämien.

## Lizenz

MIT