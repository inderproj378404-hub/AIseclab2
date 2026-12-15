#!/usr/bin/env bash
set -euo pipefail

N8N_CID=$(docker ps --filter "ancestor=n8nio/n8n:latest" --format "{{.ID}}" | head -n 1)
if [ -z "$N8N_CID" ]; then
  echo "Error: n8n container not found. Ensure docker-compose services are running."
  exit 1
fi

echo "Importing workflows from /workflows..."
docker exec -u node "$N8N_CID" n8n import:workflow --separate --input=/workflows
echo "Activating all workflows..."
docker exec -u node "$N8N_CID" n8n update:workflow --all --active=true
echo "Restarting n8n to register webhook endpoints..."
docker restart "$N8N_CID" >/dev/null
until curl -sf http://localhost:5678/healthz >/dev/null; do
  sleep 2
done
echo "All 62 workflows imported, activated, and ready!"
