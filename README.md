# OWASP LLM & AI Security n8n Lab (31 Labs + Foundations)

Complete self-contained lab environment configured for **GitHub Codespaces** where **n8n**, **Ollama (`qwen2.5:1.5b`)**, and **Qdrant** all run inside cloud containers (no local LLM installation required).

## Quick Start in GitHub Codespaces
1. Push this repository to GitHub and click **Code -> Codespaces -> Create codespace on main** (4-core / 16 GB RAM recommended).
2. `scripts/setup_codespace.sh` runs automatically on startup to:
   - Wait for containerized **Ollama** (`11434`), **Qdrant** (`6333`), and **n8n** (`5678`)
   - Pull `qwen2.5:1.5b` inside the Ollama container
   - Seed Qdrant RAG collections
   - Import and activate all **62 workflows** (`01a` through `31b`) inside n8n
3. Open the **Ports** tab in Codespaces and launch **Port 5678** to inspect any of the 62 workflows in the n8n GUI.

## Running the Foundational Behavior Tests
```bash
python3 scripts/foundations/deterministic.py
python3 scripts/foundations/probabilistic.py
python3 scripts/foundations/compare.py
python3 scripts/foundations/false_confidence.py
```

## Running All 31 Labs
```bash
python3 scripts/owasp_redteam_test.py
```
