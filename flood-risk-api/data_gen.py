"""Daten-Generator: 10k synthetische Hochwasser-Risiko-Daten (DWD+GDV-Style)."""
import csv, random, numpy as np

random.seed(42)
np.random.seed(42)

PLZ_PREFIXE = ["53", "50", "51", "52", "54", "55", "56", "57", "60", "61", "70", "71", "72"]
RISIKO_TIPPS = {
    "Low": ["Regenrinne reinigen", "Fallrohre prüfen"],
    "Medium": ["Kellerabdichtung", "Sicherungsbox installieren"],
    "High": ["Deich verstärken", "Evakuierungsplan erstellen"]
}

def generiere_plz():
    prefix = random.choice(PLZ_PREFIXE)
    return f"{prefix}{random.randint(0, 999):03d}"

def generiere_datensatz(idx):
    # Features mit realistischer Verteilung
    niederschlag = int(np.clip(np.random.lognormal(4.5, 0.8), 30, 300))
    topo_steep = np.clip(np.random.beta(2, 5), 0.05, 0.95)
    bebauung = np.clip(np.random.beta(1.5, 3), 0.1, 0.9)
    
    # Schaden basierend auf Risiko-Formel
    base_schaden = niederschlag * 100000 * (1 + topo_steep) * (1 + bebauung)
    schaden = int(base_schaden * np.random.uniform(0.7, 1.5))
    
    # Risiko-Label
    if schaden < 1_000_000:
        risiko = "Low"
    elif schaden < 10_000_000:
        risiko = "Medium"
    else:
        risiko = "High"
    
    return {
        "plz": generiere_plz(),
        "niederschlag_mm": niederschlag,
        "topo_steep": round(topo_steep, 3),
        "bebauung_p": round(bebauung, 3),
        "schaden_historisch_eur": schaden,
        "risiko": risiko
    }

def main():
    daten = [generiere_datensatz(i) for i in range(10000)]
    # Spezielle echtdaten hinzufügen (Ahrtal, Erftstadt, etc.)
    daten[0] = {"plz": "53474", "niederschlag_mm": 154, "topo_steep": 0.85, "bebauung_p": 0.72, "schaden_historisch_eur": 18000000, "risiko": "High"}
    daten[1] = {"plz": "50374", "niederschlag_mm": 150, "topo_steep": 0.45, "bebauung_p": 0.65, "schaden_historisch_eur": 12300000, "risiko": "High"}
    daten[2] = {"plz": "53757", "niederschlag_mm": 95, "topo_steep": 0.2, "bebauung_p": 0.3, "schaden_historisch_eur": 2500000, "risiko": "Medium"}
    
    with open("data/flood_data.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["plz", "niederschlag_mm", "topo_steep", "bebauung_p", "schaden_historisch_eur", "risiko"])
        writer.writeheader()
        writer.writerows(daten)
    print(f"✅ 10.000 Datensätze generiert → data/flood_data.csv")

if __name__ == "__main__":
    import os
    os.makedirs("data", exist_ok=True)
    main()