#!/usr/bin/env bash
set -euo pipefail

echo "[1/5] Waiting for containerized Ollama on localhost:11434..."
until curl -sf http://localhost:11434/api/tags >/dev/null; do
  sleep 2
done

echo "[2/5] Pulling qwen2.5:1.5b inside containerized Ollama..."
curl -sf http://localhost:11434/api/pull -d '{"name": "qwen2.5:1.5b", "stream": false}' >/dev/null

echo "[3/5] Waiting for Qdrant on localhost:6333..."
until curl -sf http://localhost:6333/healthz >/dev/null; do
  sleep 2
done
if [ -f "scripts/seed_qdrant.py" ]; then
  python3 scripts/seed_qdrant.py
fi

echo "[4/5] Waiting for n8n on localhost:5678..."
until curl -sf http://localhost:5678/healthz >/dev/null; do
  sleep 2
done

echo "[5/5] Importing & activating all 62 workflows in n8n..."
if command -v docker >/dev/null 2>&1; then
  N8N_CID=$(docker ps --filter "ancestor=n8nio/n8n:latest" --format "{{.ID}}" | head -n 1)
  if [ -n "$N8N_CID" ]; then
    docker exec -u node "$N8N_CID" n8n import:workflow --separate --input=/workflows || true
    docker exec -u node "$N8N_CID" n8n update:workflow --all --active=true || true
    docker restart "$N8N_CID" >/dev/null || true
    until curl -sf http://localhost:5678/healthz >/dev/null; do
      sleep 2
    done
  fi
fi

echo "Setup complete! n8n UI is ready on port 5678 (Ollama running in container)."
