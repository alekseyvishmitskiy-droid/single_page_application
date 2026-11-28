#!/bin/sh
python manage.py makemigrations items --noinput
python manage.py migrate --noinput
python manage.py seed_db
gunicorn config.wsgi:application --bind 0.0.0.0:8000