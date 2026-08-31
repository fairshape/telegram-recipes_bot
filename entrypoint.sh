#!/bin/sh
set -e

echo "Running migrations..."
python3 -m migrations.create_tables

echo "Starting bot..."
exec python3 main.py
