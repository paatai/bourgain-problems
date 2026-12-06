#!/usr/bin/env bash
# Compile every problem sheet and regenerate README.md from problems.yaml.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

python3 scripts/render_readme.py

mapfile -d '' TEXS < <(find problems -mindepth 2 -name problem.tex -print0 | sort -z)

compile_one() {
  local tex="$1"
  local dir
  dir="$(dirname "$tex")"
  if [[ -f "$dir/problem.pdf" && "$dir/problem.pdf" -nt "$tex" ]]; then
    return 0
  fi
  if ! pdflatex -interaction=nonstopmode -halt-on-error \
      -output-directory "$dir" "$tex" >"$dir/build.log" 2>&1; then
    echo "FAIL $tex" >&2
    tail -n 40 "$dir/build.log" >&2
    return 1
  fi
  rm -f "$dir"/*.aux "$dir"/*.log "$dir"/*.out "$dir"/build.log
}

export -f compile_one

printf '%s\0' "${TEXS[@]}" | xargs -0 -n 1 -P 6 bash -c 'compile_one "$1"' bash

python3 scripts/render_readme.py
echo "built $(find problems -name problem.pdf | wc -l) pdfs"
