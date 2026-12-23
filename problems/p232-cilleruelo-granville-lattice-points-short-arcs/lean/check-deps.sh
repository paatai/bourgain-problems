#!/usr/bin/env bash
# Check the manifest itself before using it to check every Lean input.
set -euo pipefail
cd "${1:-vendor}"
sha256sum --quiet -c - <<'HASHES'
b9b46781fe9588eb5f12cff2f1c1c910aec7d32e861a7d89b86673343ae6dabf  Access.lean
8e2fdf062ae9e2fde7a08fd61d479026487ef5f44d5046cf4cf420e2db625a7d  OAI/SHA256SUMS
HASHES
sha256sum --quiet -c OAI/SHA256SUMS
