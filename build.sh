#!/usr/bin/env bash
set -o errexit

echo ">>> Instalando dependencias..."
pip install -r requirements.txt

echo ">>> Creando migraciones si faltan..."
python manage.py makemigrations libros --noinput

echo ">>> Aplicando migraciones..."
python manage.py migrate --noinput

echo ">>> Recopilando archivos estáticos..."
python manage.py collectstatic --noinput

echo ">>> Build completado"
