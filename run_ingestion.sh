#!/bin/bash

BASE_DIR="$HOME/hcl-de-day3"

cd "$BASE_DIR" || exit 1

echo "===== Cron execution started: $(date) =====" >> logs/cron.log

./ingest_sales.sh >> logs/cron.log 2>&1

echo "===== Cron execution completed: $(date) =====" >> logs/cron.log
