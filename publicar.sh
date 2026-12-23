#!/usr/bin/env bash
# Actualiza el CV, genera las páginas, las publica en el servidor y guarda los cambios en GitHub.
set -euo pipefail
cd "$(dirname "$0")"
export DBUS_SESSION_BUS_ADDRESS=disabled:   # evita que git push se congele al entrar por SSH
[ -x .venv/bin/python ] || { python3 -m venv .venv; .venv/bin/pip install -q -r requirements.txt; }
.venv/bin/python cv.py
python3 build.py
sudo docker compose up -d --build
git add -A
git diff --cached --quiet || git commit -q -m "${1:-Actualizar página}"
timeout 60 git push
echo "Publicado: https://madridmoreno.com"
