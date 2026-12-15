# OWASP LLM & AI Security n8n Lab (31 Labs + Foundations)

## Quick Start in GitHub Codespaces
1. Open this repository in **GitHub Codespaces** (`.devcontainer/devcontainer.json` and `.devcontainer/docker-compose.yml` are pre-configured).
2. `scripts/setup_codespace.sh` automatically:
   - Waits for **Ollama** (`11434`), **Qdrant** (`6333`), and **n8n** (`5678`)
   - Pulls `qwen2.5:1.5b`
   - Seeds Qdrant RAG collections
   - Imports and activates all workflows in `workflows/`
3. Drop your existing 62 lab workflow JSON files (`01a_...` through `31b_...`) into `workflows/` (if merging with an existing checkout) and run:
   ```bash
   bash scripts/import_workflows.sh
   ```

## Running the Foundational Behavior Tests
```bash
python3 scripts/foundations/deterministic.py
python3 scripts/foundations/probabilistic.py
python3 scripts/foundations/compare.py
python3 scripts/foundations/false_confidence.py
```

## Running All 31 Labs
```bash
python3 scripts/run_all_labs.py
```
