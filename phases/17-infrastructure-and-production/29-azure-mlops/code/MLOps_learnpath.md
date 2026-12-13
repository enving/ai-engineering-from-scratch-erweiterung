# Azure MLOps: 8-Tage-Crashkurs mit Azure-Coding-Agent

---

## Voraussetzungen (einmalig einrichten)

```bash
# Azure CLI installieren (macOS)
brew install azure-cli
az login

# Azure Skills Plugin (MCP-Server) installieren
# → https://github.com/microsoft/azure-skills
# In Claude Code / GitHub Copilot / OpenCode als MCP-Server konfigurieren:
# npx @azure/skills-mcp oder via VS Code Extension


# install azure ml cli v2
https://learn.microsoft.com/en-us/azure/machine-learning/how-to-configure-cli?view=azureml-api-2&tabs=public
https://github.com/microsoft/MLOps

# optional: install development cli:
https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd?tabs=winget-windows%2Cbrew-mac%2Cscript-linux&pivots=os-windows

az extension remove -n azure-cli-ml
az extension remove -n ml

az extension add -n ml

az extension update -n ml

az login

# Subscription prüfen
az account show
az account list
```

---
2. microsoft/skills → ML python SDK Skill dazukopieren (da die azure skills nicht ml skills beinhalten)
   → git clone https://github.com/microsoft/skills
https://github.com/microsoft/skills/tree/main/.github/plugins/azure-sdk-python

# optional alle: https://github.com/microsoft/skills oder browse: https://microsoft.github.io/skills/

# Subscription prüfen
az account show
az account list
```


# Für alle Tage und alle Agenten
nimm mich bei jedem schritt bitte mit. ich möchte das direkt in ms azure sehen können

---

## Offene Punkte / Backlog

> Stand: nach Tag 0–3 (praktisch) + Tag 4 (ML Pipelines + Monitoring, konzeptionell)

### Im Repo `flood_insurance_azure_mlops` noch offen
| # | Thema | Priorität | Aufwand |
|---|---|---|---|
| 1 | **Champion-Challenger** — neues Modell vs. aktuell deployed vergleichen bevor Register | hoch | ~1h |
| 2 | **Azure ML Pipeline** — prep → train → eval als native ML-Pipeline (nicht nur GH Actions) | hoch | ~2h |
| 3 | **Data Validation Step** — Schema-Check (Features vorhanden, keine NaNs) vor Training | mittel | ~30min |
| 4 | **Staging → Production Gate** — manueller Approve-Schritt (GitHub Environments) | mittel | ~30min |
| 5 | **Managed Online Endpoint** — REST-API für Echtzeit-Scoring (kostenpflichtig, ~0.10€/h) | optional | ~1h |
| 6 | **Data Drift Monitoring** — Azure ML Monitor Job, Alert → Retraining-Trigger | optional | ~2h |
| 7 | **Rollback-Logik** — wenn deployed Modell degradiert, auto-rollback auf Vorgänger | optional | ~1h |
| 8 | **Model Card** — Dokumentation was das Modell kann/nicht kann (EU AI Act Pflicht) | optional | ~30min |

### Lernpfad noch offen
- Tag 4: Monitoring & Observability + Azure ML Pipelines ← *aktuell*
- Tag 5: FinOps (Showback/Chargeback)
- Tag 6: Responsible AI & Governance
- Tag 7: Hybrid-Architektur (Mermaid-Diagramm + Executive Summary)
- Tag 8: Interview-Vorbereitung

### Repo lokal
```
~/Documents/Dev/ai-engineering-from-scratch-erweiterung/
  phases/17-infrastructure-and-production/29-azure-mlops/
    code/MLOps_learnpath.md          ← diese Datei
    flood_insurance_azure_mlops/     ← geklontes Repo (GitHub: enving/flood_insurance_azure_mlops)
```

---

## Tag 0 — Praktischer Einstieg (bereits abgeschlossen ✅)

**Was wir gebaut haben:** KI-gestütztes Hochwasserrisiko-Scoring MVP für eine Versicherung.

### Erstellte Ressourcen (live in Azure)
```bash
Resource Group:    rg-flood-insurance-mvp  (westeurope)
ML Workspace:      flood-insurance-workspace
Storage Account:   floodinsstorage340058cf8
Compute Cluster:   flood-compute  (Standard_D2s_v3, 0-4 Nodes, für Jobs)
Compute Instance:  flood-instance (Standard_DS3_v2, für interaktives Arbeiten + VS Code)
Notebook:          Users/tristanwilms111/hochwasser-scoring-mvp.ipynb
```

### Gelernte Kernkonzepte
- **Compute Cluster vs. Compute Instance**: Cluster skaliert für Jobs (0→N), Instance ist eine dedizierte VM für interaktives Arbeiten und VS Code-Integration
- **Notebook-Storage**: Notebooks liegen im Azure File Share `code-<workspace-id>` unter `Users/<username>/` — uploadbar per `az storage file upload`
- **config.json**: Azure ML SDK braucht diese Datei im Notebook-Ordner für Workspace-Verbindung
- **CI/CD vs Azure ML Pipeline**: GitHub Actions = äußerer Trigger; Azure ML Pipeline = innere ML-Logik. GitHub Actions *ruft* Azure ML auf, ersetzt es nicht.
- **Notebook vs. Production**: Notebook ist Sandkasten für Exploration. Production-Code gehört in `train.py` + Azure ML Pipeline + GitHub Actions.

### Nächste Schritte (unser konkreter Lernpfad)
```
Schritt 1: train.py          — Code aus Notebook extrahieren          ✅ erledigt
Schritt 2: MLflow Logging    — Metriken, Parameter, Artefakte tracken  ⬜ nächster Schritt
Schritt 3: Model Registry    — Modell versionieren in Azure
Schritt 4: Deployment        — REST-Endpoint live schalten
Schritt 5: Inferenz          — API aufrufen, PLZ scoren
Schritt 6: Data Drift        — Monitoring aufsetzen
Schritt 7: CI/CD             — GitHub Actions für Auto-Retraining
```

### train.py — was es kann (vs. Notebook)
- Läuft headless als Azure ML Job (kein Klicken nötig)
- Nimmt Parameter entgegen: `--n_estimators 200 --max_depth 10`
- Loggt alles via MLflow: Metriken, Parameter, Modell-Artefakt
- Startbefehl lokal: `python train.py --n_plzs 100 --n_estimators 100`
- In Azure: `az ml job create --file job.yaml ...`

### Compute stoppen wenn nicht genutzt (Kosten sparen!)
```bash
az ml compute stop --name flood-instance \
  --resource-group rg-flood-insurance-mvp \
  --workspace-name flood-insurance-workspace
```

---

## Tag 1 — Azure ML Grundstruktur

**Ziel:** Workspace, Compute, Pipeline-Struktur konzeptionell und praktisch verstehen. Wissen, *warum* Azure ML so aufgebaut ist — nicht nur *wie* man Befehle eintippt.

---

### Prompt für den Coding-Agenten (Tag 1)

```
Du bist mein Azure-Architekt und Lernbegleiter. Ich habe Zugang zur Azure CLI und zum Azure Skills Plugin.
Mein Ziel für heute: Ich möchte Azure Machine Learning als Plattform konzeptionell und praktisch verstehen — 
auf dem Niveau eines Senior Product Managers, der Architekturentscheidungen treffen und Dienstleister briefen muss.
Ich bin kein ML-Ingenieur, aber ich habe starke Erfahrung mit Cloud-Deployments (IONOS/Docker/Terraform) 
und KI-Plattformen (OpenWebUI, RAG/ChromaDB, LLM-APIs).

Schritt 1: Erkläre mir die Grundstruktur von Azure ML:
- Was ist ein Workspace und warum ist er die Kerneinheit?
- Was sind Compute Targets (Cluster vs. Instance vs. Serverless) — wann nimmt man welches und warum?
- Was ist ein Environment in Azure ML — was löst es, welches Problem hätte ich ohne es?
- Was ist ein Data Asset / Datastore — Unterschied zu einem normalen Blob Storage?
- Was ist ein Component und was ist eine Pipeline — erkläre die Abstraktion, die dahinter steckt.

Schritt 2: Zeig mir dann, wie ich einen Azure ML Workspace per CLI anlege:
- az ml workspace create mit sinnvollen Parametern für eine datenschutz-sensitive Organisation
- Erkläre jeden Parameter den du nutzt — nicht nur was, sondern warum

Schritt 3: Erstelle eine minimale Pipeline-Definition (YAML), die zeigt:
- Einen Daten-Lade-Schritt (Data Asset als Input)
- Einen einfachen Python-Script-Step
- Einen Output (gespeichertes Modell oder Artefakt)
Erkläre, was jedes Feld in der YAML bedeutet.

Schritt 4 (Reflexion): Welche 3 Entscheidungen müsste ich als Product Manager treffen, 
bevor ich einen Azure ML Workspace für eine neue Organisation aufsetze? 
Was sind die häufigsten Fehler, die Teams dabei machen?
```

---

## Tag 2 — ML-Lifecycle: Experiment Tracking, Model Registry, Endpoints

**Ziel:** Den vollständigen Weg von Experiment → Deployment in Azure verstehen. Wissen, *warum* diese Trennung existiert und welche Governance-Vorteile sie bringt.

---

### Prompt für den Coding-Agenten (Tag 2)

```
Du bist mein Azure-Architekt und Lernbegleiter. Azure CLI und Azure Skills Plugin sind verfügbar.
Gestern habe ich Azure ML Workspaces, Compute und Pipelines verstanden.

Heute geht es um den vollständigen ML-Lifecycle: von Experiment bis zu einem deployed, überwachten Endpoint.
Ich brauche konzeptionelles Tiefenverständnis, kein oberflächliches Tutorial.

Schritt 1 — Experiment Tracking:
- MLflow ist in Azure ML integriert. Erkläre die Beziehung: Was macht Azure ML zusätzlich zu MLflow?
- Was ist ein Run, was ist ein Experiment? Was passiert mit diesen Objekten wenn ein Team 6 Monate lang arbeitet?
- Zeig mir, wie ein Python-Script einen Run mit Metriken, Parametern und Artefakten loggt.
- Wie greife ich per CLI oder SDK auf gespeicherte Runs zu? Zeig mir 2 nützliche CLI-Befehle.

Schritt 2 — Model Registry:
- Was ist der Unterschied zwischen einem MLflow-Artefakt und einem registrierten Modell in Azure ML?
- Was bedeutet Model Versioning — was passiert, wenn ich dasselbe Modell neu trainiere?
- Zeig mir: az ml model create und az ml model list — erkläre die Flags.
- Welche Governance-Informationen kann ich an ein Modell anhängen (Tags, Labels, Properties)?

Schritt 3 — Endpoints & Deployment:
- Was ist der Unterschied zwischen Managed Online Endpoint und Batch Endpoint — wann nutze ich welches?
- Zeig mir eine minimale deployment.yaml für einen Managed Online Endpoint.
- Was passiert bei einem Endpoint-Update — wie funktioniert Blue/Green Deployment in Azure ML?
- Was kostet ein Managed Online Endpoint grob — welche Cost-Treiber muss ich kennen?

Schritt 4 — Architektur-Entscheidung:
Eine Organisation hat 5 KI-Use-Cases mit unterschiedlichen Nutzungsmustern (täglich 1 Batch-Job, 
3 Real-Time-APIs mit < 100 Requests/Tag, 1 großer nächtlicher Scoring-Job). 
Welche Endpoint-Typen würdest du empfehlen und warum? Begründe nach Kosten und Komplexität.
```

---

## Tag 3 — Azure Arc: Hybrid-Infrastruktur (Hetzner/On-Prem + Azure)

**Ziel:** Verstehen, wie man externe Cluster (Hetzner, On-Prem) an das Azure-Ökosystem anbindet — ohne Daten in die Cloud zu verschieben. Das ist die Schlüsselantwort auf DSGVO + MLOps gleichzeitig.

---

### Prompt für den Coding-Agenten (Tag 3)

```
Du bist mein Azure-Architekt und Lernbegleiter. Ich möchte heute Azure Arc im Kontext einer 
Organisation verstehen, die hochsensible Daten hat (personenbezogene Daten, sensible Geschäftsdaten) 
die physisch in Deutschland bleiben müssen — auf Servern bei einem Cloud-Anbieter.
Gleichzeitig will die Organisation das Azure-Ökosystem für MLOps nutzen (Azure ML, Monitoring, Policy).
```

---

## Tag 4 — Monitoring & Observability für KI-Systeme

**Ziel:** Verstehen, was "Model Monitoring" und "Observability" in Azure konkret bedeutet — Drift-Konzepte, Latenz-Tracking, Alerting. Den Unterschied zwischen App-Monitoring und ML-Monitoring kennen.

---

### Prompt für den Coding-Agenten (Tag 4)

```
Du bist mein Azure-Architekt und Lernbegleiter. Heute geht es um Monitoring und Observability 
für KI-Systeme in Azure. Ich brauche ein solides konzeptionelles Verständnis, 
weil ich in meiner Rolle Monitoring-Konzepte bewerten, spezifizieren und gegenüber der Geschäftsführung 
vertreten muss — ohne selbst Data Scientist zu sein.

Schritt 1 — Grundbegriffe präzise erklären:
- Was ist Data Drift? Gib mir ein konkretes Beispiel aus dem Versicherungsbereich.
- Was ist Concept Drift? Worin unterscheidet er sich von Data Drift?
- Was ist Prediction Drift / Model Drift? Wie merke ich, dass ein Modell schlechter wird, ohne die Ground Truth zu kennen?
- Was ist Latency Monitoring — warum ist das bei ML-Endpunkten anders als bei normalen APIs?

Schritt 2 — Azure ML Model Monitoring:
- Was kann Azure ML Model Monitoring Out-of-the-Box — ohne eigenen Code?
- Wie richte ich eine Monitoring-Job-Konfiguration ein? Zeig mir eine minimale YAML.
- Welche Metriken werden standardmäßig berechnet (Jensen-Shannon, PSI, o.ä.) — erkläre die wichtigsten.
- Wie triggern Alerts — zeig mir den Weg von Monitoring → Alert → E-Mail/Teams-Benachrichtigung.

Schritt 3 — Application Insights für ML-Endpoints:
- Was erfasst Application Insights bei einem Azure ML Endpoint automatisch?
- Wie integriere ich Custom Metrics aus meinem Scoring-Script?
- Zeig mir einen KQL-Query, der die durchschnittliche Antwortzeit und Fehlerrate eines Endpoints abfragt.

Schritt 4 — Observability-Strategie:
Ich muss ein Monitoring-Konzept für 5 produktive KI-Systeme erstellen.
Welche 4-5 Standard-KPIs würdest du für jedes Modell definieren?
Was sollte ein wöchentlicher Monitoring-Report an die IT-Leitung enthalten?
Was sind die häufigsten Monitoring-Fehler, die Teams in den ersten 6 Monaten machen?
```

---

## Tag 5 — FinOps: Cloud-Kostentransparenz, Showback & Chargeback

**Ziel:** Verstehen, wie Cloud-Kosten in Azure transparent gemacht, zugeordnet und berichtet werden — das ist explizit in der Stellenanzeige gefordert. Showback vs. Chargeback als Konzepte und Implementierung kennen.

---

### Prompt für den Coding-Agenten (Tag 5)

```
Du bist mein Azure-Architekt mit FinOps-Expertise. Heute geht es um Cloud-Kostentransparenz in Azure.
Die Stellenbeschreibung, für die ich mich vorbereite, nennt explizit: "Kostensteuerung (Cloud-Kostentransparenz, 
Showback/Chargeback) und Vertragsmanagement mit Providern/Partnern."
Ich muss das konzeptionell verstehen und einen Ansatz vorstellen können.

Schritt 1 — Konzepte klären:
- Was ist der Unterschied zwischen Cost Transparency, Showback und Chargeback?
- In welchem Reifegrad einer IT-Organisation setzt man welches Modell ein?
- Was ist eine Cost Center-Logik in Azure und wie bildet man Fachbereiche ab?

Schritt 2 — Azure Cost Management:
- Was sind Tags in Azure und wie nutzt man sie für Kostenallokation? Zeig mir ein Tag-Schema für eine Organisation mit mehreren Abteilungen und 5 KI-Use-Cases.
- Wie legt man einen Cost Alert an — zeig mir az costmanagement oder Portal-Äquivalent.
- Was ist ein Budget in Azure Cost Management und welche Trigger gibt es (50%, 80%, 100%)?
- Wie exportiert man Kostendaten für monatliche Showback-Reports? In welchem Format?

Schritt 3 — Showback-Report designen:
Entwirf das Inhaltsverzeichnis und die wichtigsten 3 Kennzahlen für einen monatlichen Showback-Report,
der an die IT-Leitung und an einzelne Abteilungen geht:
- Was sieht die IT-Leitung?
- Was sieht eine Abteilung (nur ihre eigenen Zahlen)?
- Wie wird ein KI-Use-Case-Kosten einer Abteilung zugeordnet?

Schritt 4 — Quick-Win-Empfehlungen:
Eine neue KI-Plattform in Azure startet in 3 Monaten. Was sind die 3 wichtigsten FinOps-Maßnahmen, 
die ich von Anfang an einbauen muss, damit Kostentransparenz später kein Projektaufwand wird, 
sondern automatisch entsteht?
Was ist die häufigste FinOps-Falle, in die neue Azure-Teams tappen?
```

Schritt 4 — Quick-Win-Empfehlungen:
Eine neue KI-Plattform in Azure startet in 3 Monaten. Was sind die 3 wichtigsten FinOps-Maßnahmen, 
die ich von Anfang an einbauen muss, damit Kostentransparenz später kein Projektaufwand wird, 
sondern automatisch entsteht?
Was ist die häufigste FinOps-Falle, in die neue Azure-Teams tappen?
```

---

## Tag 6 — Responsible AI & Governance in Azure

**Ziel:** Das Azure Responsible AI Dashboard, Rollen-/Rechtemanagement, Audit-Logging und EU AI Act-Kategorisierung im Azure-Kontext verstehen. Das ist der "Governance"-Kern der Stelle.

---

### Prompt für den Coding-Agenten (Tag 6)

```
Du bist mein Azure-Architekt mit Governance- und Responsible-AI-Expertise.
Heute geht es um Responsible AI, Governance und Compliance in Azure ML.
Ich bereite mich auf eine Rolle vor, bei der ich "DSGVO-Konformität, Informationssicherheit, 
KI-Governance, Rollen- & Rechtemanagement, Auditfähigkeit und Responsible-AI-Leitlinien" 
sicherstellen muss — für eine Organisation, die dem EU AI Act unterliegt.

Schritt 1 — Azure Responsible AI Dashboard:
- Was zeigt das RAI-Dashboard und für welche Modelltypen funktioniert es?
- Welche 6 Säulen deckt es ab (Fairness, Reliability, Privacy, Inclusiveness, Transparency, Accountability)?
- Wie integriert man das RAI-Dashboard in eine Azure ML Pipeline?
- Was sind die Grenzen des Tools — was muss ich zusätzlich tun?

Schritt 2 — Rollen & Rechte in Azure ML:
- Erkläre die wichtigsten Built-in Roles für Azure ML (Owner, Contributor, AzureML Data Scientist, AzureML Reader).
- Wie würde ich RBAC für folgendes Szenario designen: 
  * IT-Team (Full Access zu Workspace und Compute)
  * Fachbereich-Analyst (kann Experimente starten, aber keine Compute-Cluster erstellen)
  * Externe Dienstleister (dürfen Code deployen, aber keine Daten-Assets sehen)
  * Audit/Compliance-Team (Read-Only auf alles)
- Zeig mir: az role assignment create für einen dieser Fälle.

Schritt 3 — Auditfähigkeit:
- Welche Aktionen werden in Azure ML automatisch geloggt (Activity Log, Diagnostic Log)?
- Wie konfiguriere ich Diagnostic Settings, um Logs in einen Log Analytics Workspace zu schreiben?
- Welcher KQL-Query gibt mir alle Modell-Deployments der letzten 30 Tage mit User und Timestamp?
- Was ist der Unterschied zwischen Activity Log und Resource Log in diesem Kontext?

Schritt 4 — EU AI Act Praxis:
- Welche Risikoklassen definiert der EU AI Act (Artikel 6-7) und welche Beispiele passen zu einer Organisation im regulierten Sektor?
- Was fordert der EU AI Act konkret für "High-Risk-AI" in Bezug auf Dokumentation und Monitoring?
- Welche Azure-Tools helfen dabei, diese Anforderungen zu erfüllen?
- Formuliere 3 Fragen, die ich dem IT-Abteilungsleiter stellen sollte, um den tatsächlichen Regulierungsscope zu verstehen.
```

---

## Tag 7 — Hybrid-Architektur: Alles zusammenführen

**Ziel:** Auf Basis der Vorarbeit eine plausible Hybrid-Zielarchitektur entwerfen — externer Anbieter + Azure Arc + Azure ML + M365 — und als 1-Pager formulieren. Das ist das Kernstück des Gesprächs.

---

### Prompt für den Coding-Agenten (Tag 7)

```
Du bist mein Azure Solution Architect. Ich brauche heute deine Hilfe, eine realistische 
KI-Zielarchitektur für eine spezifische Organisation zu entwerfen.

Kontext der Organisation:
- Eine große Organisation im regulierten Sektor
- Mehrere hundert Mitarbeiter, Organisationsstruktur
- IT-Team: aktuell 3-4 Personen, wächst auf ~8-10 in den nächsten 2 Jahren
- Cloud-Strategie: Cloud-first, Microsoft M365 bereits eingeführt (Exchange Online, OneDrive, Teams)
- Datensituation: heterogen, kein Dokumentenmanagementsystem, Daten liegen verteilt
- Sensible Daten: Abteilung mit sensiblen Geschäftsdaten
- Bestehende Infrastruktur: Server bei einem externen Anbieter für verschiedene Dienste
- Regulierung: DSGVO, mögliche EU AI Act-Relevanz (High-Risk-AI in reguliertem Sektor)
- KI-Status: bisher nur ChatGPT als Pilot, keine produktive KI-Infrastruktur, keine KI-Verträge
- Strategie: Cloud-first, souverän, kein US-Datentransfer für sensible Daten

Aufgabe 1 — Zielarchitektur entwerfen:
Entwirf eine realistische KI-Plattform-Zielarchitektur für Jahr 1 (nicht Wunschvorstellung, sondern machbar mit kleinem Team und externen Dienstleistern):
- Welche Azure-Dienste kommen in den Core-Stack (Azure ML, Azure OpenAI, Azure API Management, Entra ID, etc.)?
- Wie werden externe Daten über Azure Arc angebunden?
- Wie wird M365 (Copilot for M365?) integriert oder abgegrenzt?
- Welche Sicherheitsschicht: Private Endpoints, Virtual Network, Managed Identity?
- Was bleibt On-Prem/extern — was geht in Azure?

Aufgabe 2 — Architekturdiagramm als Mermaid:
Erstelle ein Mermaid-Diagramm, das die Architektur visualisiert:
- Externer Cluster (Arc-enabled) ↔ Azure Arc ↔ Azure ML
- M365/Entra ID als Identity Layer
- Azure API Management als Gateway für interne und externe KI-APIs
- Monitoring/Governance Layer

Aufgabe 3 — Kritische Einschätzung:
Was sind die 3 größten Risiken bei diesem Ansatz für eine Organisation dieser Größe?
Was würde du anders empfehlen, wenn das Budget um 50% reduziert wird?
Welche 2 Dienstleister-Typen (nicht konkrete Namen, sondern Profile) würdest du für den Aufbau empfehlen?

Aufgabe 4 — Executive Summary:
Schreib einen 5-Satz Executive Summary der Architektur, der für einen stellvertretenden Geschäftsführer 
ohne Cloud-Expertise verständlich ist.
```

---

## Tag 8 — Interview-Vorbereitung: Talking Points schärfen

**Ziel:** Alle Inhalte der Woche in Gesprächsform bringen. Schwierige Fragen vorbereiten. Lücken klar und positiv formulieren.

---

### Prompt für den Coding-Agenten (Tag 8)

```
Du bist mein Interview-Coach für eine technische Führungsposition. 
Hilf mir, mich auf ein zweites Gespräch vorzubereiten.

Gesprächspartner:
- IT-Abteilungsleiter (technisch, prüft auf Herz und Nieren, direkte Fachfragen zu Architektur)
- Stellvertretender Hauptgeschäftsführer (strategisch, will Vision und Führungsverständnis sehen)

Stelle: Senior IT Project Manager — AI Platforms & Systems
Organisation: Eine große Organisation im regulierten Sektor
Kernaufgaben: KI-Portfolio aufbauen, Cloud-first-Strategie umsetzen, MLOps verantworten, 
Governance sicherstellen, Dienstleister managen, Abteilungen befähigen.

Mein Hintergrund (Stärken):
- KI-Plattform-Aufbau von Null: OpenWebUI, Mistral, RAG/ChromaDB, MCP, n8n auf IONOS (produktiv)
- Governance & EU AI Act: Compliance-Strukturen, Change Management, Spotlight-Foren
- Strategische Erfahrung: Bundesbehörden, Organisationen, Projektleitung, ~5 Mio. € Budget-Akquisition
- Technischer Stack: Python, Docker, Terraform, n8n, ChromaDB, Claude Code

Meine ehrlichen Lücken (die ich nicht verstecken will):
- Azure/AWS: konzeptuell gut, produktiv war ich auf IONOS — ich sage das direkt und drehe es positiv
- MLOps-Engineering: ich verstehe den Lifecycle, habe aber keine Hand-on-Erfahrung mit Azure ML Pipelines
- Kubernetes: kaum praktische Berührung

Aufgabe 1 — Schwierige Fragen simulieren:
Stelle mir 8 der härtesten Fragen, die der IT-Abteilungsleiter stellen könnte — 
besonders zu Azure ML, MLOps, Arc, Governance und Kostensteuerung.
Gib mir nach jeder Frage eine Muster-Antwort, die ehrlich, kompetent und auf meine Stärken fokussiert ist.

Aufgabe 2 — Lücken positiv formulieren:
Hilf mir, meine Azure-Lücke in einem Satz zu formulieren, der:
a) ehrlich ist
b) zeigt, dass ich es kompensiere (durch Azure Skills + Coding Agent + schnelles Lernen)
c) das IONOS-Argument als Stärke positioniert

Aufgabe 3 — Mein Kernargument für den stellv. Geschäftsführer:
Formuliere ein 90-Sekunden-Statement (spoken word, nicht Foliensprache), das erklärt:
"Warum bin ich die richtige Person für diese Stelle?" — 
Mit Bezug auf Verbandserfahrung, KI-Plattform-Aufbau und dem Ansatz KI-Copilot als Team-Multiplikator.

Aufgabe 4 — OKR-Verteidigung:
Ich werde 3 OKRs für Jahr 1 vorstellen. Formuliere 3 Einwände, die der IT-Abteilungsleiter dagegen bringen könnte, 
und gib mir eine souveräne Antwort auf jeden.
```

---

## Zusammenfassung: Was du nach 8 Tagen kannst

| Kompetenz | Vorher | Nachher |
|---|---|---|
| Azure ML Workspace & Pipelines | konzeptuell | produktiv erprobt |
| ML-Lifecycle (Tracking → Registry → Endpoint) | konzeptuell | praktisch verstanden + CLI-Erfahrung |
| Azure Arc Hybrid-Architektur | unbekannt | erklärbar + Architektur skizzierbar |
| Monitoring & Observability (ML) | unbekannt | Konzepte + Azure-Tools bekannt |
| FinOps / Showback / Chargeback | unbekannt | vollständig verstanden + Ansatz formulierbar |
| Responsible AI + EU AI Act (Azure) | teilweise | institutionell verankert im Gespräch |
| Zielarchitektur | vage | als Mermaid-Diagramm + Executive Summary |
| Interview Talking Points | unklar | scharf und ehrlich formuliert |

**Kernbotschaft für das Gespräch:**
> "Ich nutze Azure Skills + Coding-Agenten als Infrastruktur-Copiloten — nicht um Code zu vibe-coden, 
> sondern um Architekturentscheidungen zu begründen, Dienstleister zu briefen und IaC-Vorlagen 
> qualitätsgesichert zu erstellen. Das ist die einzige realistische Antwort auf den Ressourcendruck 
> eines wachsenden IT-Teams — und es ist genau der Ansatz, den ich mitbringe."
