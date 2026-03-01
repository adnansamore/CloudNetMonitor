#!/bin/sh
# wait-for-db.sh
# Usage: ./wait-for-db.sh db uvicorn main:app --host 0.0.0.0 --port 8000 --reload

set -e

host="$1"
shift
cmd="$@"

echo "Waiting for PostgreSQL at $host:5432..."
until pg_isready -h "$host" -p 5432 -U postgres; do
  sleep 1
done

echo "PostgreSQL is up. Starting backend..."
exec $cmd