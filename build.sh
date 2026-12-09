
#!/usr/bin/env bash

set -o errexit

# Install project dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Prepare static files
python manage.py collectstatic --no-input

# Apply database migrations
python manage.py migrate
