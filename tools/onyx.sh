#!/usr/bin/env bash
# Onyx Lite (self-hosted AI chat over your own documents) in Docker.
#   tools/onyx.sh up | down | status | logs      -> http://localhost:3000
# First "up" downloads about 4 GB. Files and the generated .env live in ~/onyx.
set -euo pipefail
ROOT="${ONYX_HOME:-$HOME/onyx}"; DC="$ROOT/deployment/docker_compose"
if [ ! -f "$DC/docker-compose.yml" ]; then
  tmp="$(mktemp -d)"
  git clone --depth 1 -q https://github.com/onyx-dot-app/onyx "$tmp/onyx"
  mkdir -p "$ROOT" && cp -r "$tmp/onyx/deployment" "$ROOT/" && rm -rf "$tmp"
fi
cd "$DC"
if [ ! -f .env ]; then
  (umask 077; sed -e "s/^USER_AUTH_SECRET=.*/USER_AUTH_SECRET=$(openssl rand -hex 32)/" \
    -e "s/^POSTGRES_PASSWORD=.*/POSTGRES_PASSWORD=$(openssl rand -hex 16)/" \
    -e 's/^COMPOSE_PROFILES=.*/COMPOSE_PROFILES=/' \
    -e 's/^FILE_STORE_BACKEND=.*/FILE_STORE_BACKEND=postgres/' env.template > .env
  printf 'HOST_PORT=127.0.0.1:3000\nHOST_PORT_80=127.0.0.1:8088\n' >> .env)
fi
if ! docker info >/dev/null 2>&1; then
  # cloud container: no service manager, so start the daemon ourselves
  if [ "$(uname -s)" = Linux ] && [ "$(id -u)" = 0 ]; then
    nohup dockerd >/tmp/dockerd.log 2>&1 &
    for _ in $(seq 20); do docker info >/dev/null 2>&1 && break; sleep 1; done
  else echo "Docker is not running - start Docker Desktop first." >&2; exit 1; fi
fi
dc() { docker compose -f docker-compose.yml -f docker-compose.onyx-lite.yml "$@"; }
case "${1:-status}" in
  up) dc up -d && echo "Onyx: http://localhost:3000" ;;
  down) dc down ;;
  logs) dc logs --tail 80 ;;
  status) dc ps ;;
  *) echo "usage: $0 up|down|status|logs" >&2; exit 2 ;;
esac
