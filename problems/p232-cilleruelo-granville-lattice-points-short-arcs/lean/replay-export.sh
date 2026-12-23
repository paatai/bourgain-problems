#!/usr/bin/env bash
# Replay the proof of the integer-pair statement, including its transitive dependencies.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
lake build P232
lake env leanexport P232 -- ShortArc.integer_pairs > "$tmp/p232.ndjson"
lake env leanchecker --from-export "$tmp/p232.ndjson"
lake env leanchecker-paranoid --from-export "$tmp/p232.ndjson"
