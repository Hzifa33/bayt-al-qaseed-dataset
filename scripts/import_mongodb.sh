#!/usr/bin/env bash
# One-command MongoDB importer for Bayt Al-Qaseed Dataset
# Usage: ./scripts/import_mongodb.sh "mongodb://localhost:27017/bayt_al_qaseed" ./downloads
set -euo pipefail

MONGO_URI="${1:?Usage: $0 <MONGODB_URI> [DOWNLOAD_DIR]}"
DATA_DIR="${2:-./downloads}"

echo "==> Importing poets.jsonl.gz into collection 'poets'..."
gzip -dc "$DATA_DIR/poets.jsonl.gz" | mongoimport --uri="$MONGO_URI" --collection=poets --drop

echo "==> Importing poems.jsonl.zst into collection 'poems'..."
zstd -dc "$DATA_DIR/poems.jsonl.zst" | mongoimport --uri="$MONGO_URI" --collection=poems --drop

echo "==> Importing featured_verses.json into collection 'featured_verses'..."
mongoimport --uri="$MONGO_URI" --collection=featured_verses --jsonArray --drop --file="$DATA_DIR/featured_verses.json"

echo "✓ Bayt Al-Qaseed imported successfully into MongoDB!"
