#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────
# build.sh — Script de despliegue para Render.com
# Render lo ejecuta automáticamente en cada deploy.
# ─────────────────────────────────────────────────────────
set -o errexit   # abortar si cualquier comando falla

echo ">>> Instalando dependencias..."
pip install -r requirements.txt

echo ">>> Recopilando archivos estáticos..."
python manage.py collectstatic --no-input

echo ">>> Aplicando migraciones..."
python manage.py migrate

echo ">>> Build completado ✅"
