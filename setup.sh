#!/bin/bash
set -e

source .env

IN_FILE="${1:-$IN_FILE}"
N="${2:-$N}"
KEEP_PWD="${3:-$KEEP_PWD}"
SIMPLE_PWD="${4:-$SIMPLE_PWD}"
PWD_SIZE="${5:-$PWD_SIZE}"

mkdir -p seed
rm db.sqlite3 > /dev/null
touch db.sqlite3
python3 manage.py migrate > /dev/null
python3 manage.py createsuperuser --noinput --username $DJANGO_SUPERUSER_USERNAME --email $DJANGO_SUPERUSER_EMAIL
python3 seedGEN.py $IN_FILE $N $KEEP_PWD $SIMPLE_PWD $PWD_SIZE
python3 manage.py loaddata seed/data_$N.json > /dev/null
python3 manage.py generate_santa

