docker exec -it -u postgres cbdt-datastore \
psql -d buildpulse -c "COPY (
SELECT id, name, status, created_at, finished_at, duration, commit->>'id' as commit, project_id as project,
       CASE WHEN status = 'failed' THEN logs ELSE NULL END as log
FROM public.job
WHERE project_id=3472737)
TO STDOUT WITH CSV HEADER" > inkscape.csv
