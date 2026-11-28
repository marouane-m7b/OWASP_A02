#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PIDFILE="$ROOT/evidence/.lab.pid"
case "${1:-}" in
  stop)
    if [[ -f "$PIDFILE" ]]; then
      pid="$(cat "$PIDFILE")"
      kill -TERM -- "-$pid" 2>/dev/null || true
      rm -f "$PIDFILE"
    fi
    ;;
  vulnerable|corrected|security-default|secure)
    "$0" stop
    case "$1" in
      vulnerable) profiles=presecurity,vulnerable ;;
      corrected) profiles=presecurity ;;
      *) profiles="$1" ;;
    esac
    LOGFILE="$ROOT/evidence/startup-$1.log"
    cd "$ROOT/security-a02"
    setsid ./mvnw -B -o spring-boot:run "-Dspring-boot.run.profiles=$profiles" > "$LOGFILE" 2>&1 < /dev/null &
    echo "$!" > "$PIDFILE"
    for ((attempt=0;attempt<60;attempt++)); do
      if grep -q 'Started SecurityA02Application' "$LOGFILE"; then
        echo "Started stage: $1 (http://localhost:8080)"
        exit 0
      fi
      if ! kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
        tail -30 "$LOGFILE"
        exit 1
      fi
      sleep 1
    done
    tail -30 "$LOGFILE"
    exit 1
    ;;
  *) echo 'Usage: ./scripts/lab.sh {vulnerable|corrected|security-default|secure|stop}'; exit 2 ;;
esac
