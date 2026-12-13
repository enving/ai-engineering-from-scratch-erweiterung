# AGENTS.md — ai-engineering-from-scratch-erweiterung

> Curriculum-Repo (428 Lessons, 20 Phasen). Router, kein Handbuch.
> Details stehen in den verlinkten Dateien — nur bei Bedarf laden.

## Lesen vor Handeln

1. `ROADMAP.md` — Status + Stunden je Phase (Quelle für Pfade/Zeiten).
2. `LESSON_TEMPLATE.md` — Pflichtstruktur für neue Lessons.
3. `phases/<phase>/<lesson>/docs/en.md` — Lehrtext der Lesson.
4. `.claude/skills/repo-werkzeuge/SKILL.md` — Werkzeug-Inventur + Agent-Nutzung.

## Werkzeuge (wo was liegt)

- Skills installiert: `.claude/skills/find-your-level/SKILL.md`,
  `.claude/skills/check-understanding/SKILL.md`
- 373 Skills + 99 Prompts: `phases/*/…/outputs/skill-*.md`,
  `phases/*/…/outputs/prompt-*.md`
- 365 runnable Implementierungen: `phases/*/…/code/main.py` (bzw. `*.py`)
- Scaffolding: `scripts/scaffold-lesson.sh <phase-dir> <NN-slug> "[Titel]"`
- Workbench-Pack (AGENTS-Router, Schemas, Scripts):
  `phases/14-agent-engineering/42-agent-workbench-capstone/outputs/agent-workbench-pack/`
- Permission-Wissen: `phases/15-autonomous-systems/10-claude-code-permission-modes/`

## Verifikation (Pflicht)

- Lesson-Code: `python3 phases/<phase>/<lesson>/code/main.py`
- Neue Lesson: `bash scripts/scaffold-lesson.sh` erzeugt `code/ notebook/ docs/ outputs/`
- Kein Commit ohne `git status --short` + `git diff --stat` vorher.

## Wofür ein Agent dieses Repo nutzt

- Einstufung/Quiz: `/find-your-level`, `/check-understanding <0-19>`
- Lesson nachbauen: `code/` lesen → from-scratch verstehen → `docs/en.md`-Übung
- Artefakt wiederverwenden: passendes `outputs/skill-*.md` / `prompt-*.md` kopieren,
  nicht neu erfinden. Quelle: Phase 13 (Tools/MCP), 14 (Agent-Loop, Memory,
  Workbench), 15 (Safety), 16 (Multi-Agent), 19 (Capstones).
- Neues Repo aufsetzen: Workbench-Pack per `bin/install.sh` übernehmen.

## --dangerously-skip-permissions (= bypassPermissions)

- Entspricht `bypassPermissions` aus Phase 15·10: alles ohne Rückfrage.
- **Verboten:** auf diesem Repo mit uncommitted Changes, mit Credentials
  (AWS/GCP/GitHub-PAT), mit Netz-Egress, unbeaufsichtigt >30 Min ohne Audit-Plan.
- **Erlaubt:** nur im wegwerfbaren Container/Sandbox ohne Secrets, mit
  `max_turns` + `max_budget_usd` + Trajectory-Audit danach.
- Standard stattdessen: `default` (interaktiv), `acceptEdits` (Refactor),
  `plan` (unbekannte Aufgabe / prod-nah). Siehe `skill-permission-mode-picker.md`.
