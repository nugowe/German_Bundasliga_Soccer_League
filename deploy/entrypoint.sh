#!/bin/sh
set -eu

python manage.py migrate --noinput
gunicorn soccerleaguetables.wsgi:application \
    --bind 127.0.0.1:8000 \
    --workers "${GUNICORN_WORKERS:-2}" \
    --access-logfile - \
    --error-logfile - &

exec nginx -g 'daemon off;'
