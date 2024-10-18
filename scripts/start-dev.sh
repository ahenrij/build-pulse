#! /usr/bin/env bash

# Start container services
docker compose up -d --force-recreate

# Run migration
./scripts/pre-start.sh

# Start API
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
