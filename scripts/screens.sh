#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
case "${1:-}" in
  04) ;;
  05|06|07) ./scripts/lab.sh vulnerable ;;
  08) ./scripts/lab.sh security-default ;;
  09|10|11|12) ./scripts/lab.sh secure ;;
  *) echo 'Usage: ./scripts/screens.sh 04 ... 12 (one number per invocation)'; exit 2 ;;
esac
clear
python3 scripts/capture.py "$1"
