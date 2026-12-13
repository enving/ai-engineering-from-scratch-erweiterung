Tag 1: Azure ML Grundstruktur
Dein Prompt für Tag 1 (kannst du 1:1 an deinen Coding-Agenten übergeben):
Du bist mein Azure-Architekt und Lernbegleiter. Ich habe Zugang zur Azure CLI und zur ml extension.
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