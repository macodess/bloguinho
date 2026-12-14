#!/bin/bash
if [ $# -eq 0 ]; then
    python manage.py runserver
else
    python manage.py "$@"
fi