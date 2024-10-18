#! /usr/bin/env bash

# Run migration
./scripts/pre-start.sh

# Start API
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
