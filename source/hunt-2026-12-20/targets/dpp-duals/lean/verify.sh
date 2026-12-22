#!/bin/bash
# Full check from scratch, 5 to 10 minutes on 2 threads: rebuild, axioms, kernel replay (leanchecker) and an
# independent checker (nanoda) for the four main theorems. Result: verify.log
set -o pipefail
cd "$(dirname "$0")"; . ./env.sh; export PATH="$TC/bin:$PATH"
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
{
  echo "== $(date -u '+%Y-%m-%d %H:%M UTC'), $(lean --version)"
  echo "== forbidden words in the sources (expected: none)"
  grep -nw "sorry\|admit\|axiom\|native_decide\|unsafe\|implemented_by\|extern\|opaque" DPPDuals/*.lean
  echo "== build"
  rm -rf .build; ./build.sh || exit 1
  echo "== leanchecker (one module per call)"
  for f in DPPDuals/*.lean; do
    m=DPPDuals.$(basename "$f" .lean)
    if nice -n 5 leanchecker "$m"; then echo "ok $m"; else echo "FAILED $m"; exit 1; fi
  done
  echo "== nanoda: the four main theorems with everything they depend on"
  nice -n 5 leanexport DPPDuals.Complex -- DPPDuals.theorem1 DPPDuals.negativeAnswer \
    DPPDuals.theorem1C DPPDuals.negativeAnswerC > "$T/export" || exit 1
  touch "$T/pp"
  cat > "$T/config.json" <<J
{"export_file_path": "$T/export", "use_stdin": false,
 "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"], "unpermitted_axiom_hard_error": true,
 "nat_extension": true, "string_extension": true, "num_threads": 2,
 "pp_declars": ["DPPDuals.theorem1", "DPPDuals.negativeAnswer", "DPPDuals.theorem1C", "DPPDuals.negativeAnswerC"],
 "pp_output_path": "$T/pp", "pp_to_stdout": false, "print_success_message": true}
J
  nice -n 5 nanoda_bin "$T/config.json" || exit 1
  echo "theorems and axioms seen by nanoda:"; grep -v '^$' "$T/pp"
  echo "== all checks passed"
} 2>&1 | tee verify.log
