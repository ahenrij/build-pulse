#! /usr/bin/env bash

# Run database backup
docker exec -t postgres pg_dumpall -c -U postgres > ./buildpulse-$(date +%Y-%m-%d).sql
