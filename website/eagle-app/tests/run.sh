#!/bin/bash
# Tests on a throwaway Postgres: ./run.sh   Needs Postgres 15+, node, and `npm install` here once.
set -e
cd "$(dirname "$0")"
BIN=${PGBIN:-$(ls -d /usr/lib/postgresql/*/bin 2>/dev/null | tail -1)}
export PGPORT=5499 PGHOST=127.0.0.1 PGUSER=postgres
DIR=$(mktemp -d); as() { if [ "$(id -u)" = 0 ]; then chown -R postgres "$DIR"; su postgres -s /bin/bash -c "$*"; else bash -c "$*"; fi; }
trap 'as "$BIN/pg_ctl -D $DIR/d -m immediate stop" >/dev/null 2>&1; rm -rf "$DIR"' EXIT
as "$BIN/initdb -D $DIR/d -U postgres -A trust" >/dev/null
as "$BIN/pg_ctl -D $DIR/d -o '-p 5499 -k $DIR' -l $DIR/log -w start" >/dev/null
for d in access app; do
  "$BIN/createdb" t_$d
  psql -q -v ON_ERROR_STOP=1 -d t_$d -f pre.sql
  # twice: the file must be safe to run again
  for i in 1 2; do psql -q -v ON_ERROR_STOP=1 -d t_$d -f ../server/schema.sql 2>&1 | grep -v NOTICE | grep -v 'does not exist, skipping' || true; done
done
psql -q -d t_app -c "insert into public.staff(user_id,name,role) select id,'Owner','owner' from auth.users where email='owner@x.test'"
EFDB=t_access node access.js > "$DIR/a.txt" 2>&1 & A=$!
EFDB=t_app node app.js > "$DIR/b.txt" 2>&1 & B=$!
R=0; wait $A || R=1; grep -E '!!|PASS|PROBLEM|Error' "$DIR/a.txt" || true; [ -n "$V" ] && cat "$DIR/a.txt"
wait $B || R=1; cat "$DIR/b.txt"
exit $R
