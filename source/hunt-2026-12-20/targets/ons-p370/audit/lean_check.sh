#!/usr/bin/env bash
# Rebuild and audit the author's P370 Lean module (github.com/lluiseriksson/bourgain-problems-lean,
# commit 6888100d3a48, folder P370; archive in ../refs/bpl-6888100d.tar.gz) with the local Lean 4.36.0.
# The author's verify.sh cannot run as shipped: it copies lake-manifest.json, proof.tex and proof.pdf,
# which are not in the folder.  This script performs its Lean steps only.
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
here=$(cd "$(dirname "$0")" && pwd)
src="$here/../refs/bpl/bourgain-problems-lean-6888100d3a48/P370"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp "$src/P370.lean" "$src/lean-toolchain" "$src/lakefile.toml" "$work/"
cd "$work"
sha256sum P370.lean
lean --version
python3 - <<'PY'
import re
from pathlib import Path
src = Path("P370.lean").read_text()
print("imports:", re.findall(r"^import (.*)$", src, re.M))
print("forbidden tokens (sorry/admit/axiom/native_decide/unsafe/implemented_by/extern/opaque):",
      re.findall(r"\b(sorry|sorryAx|admit|axiom|native_decide|unsafe|ofReduceBool|implemented_by|extern|opaque)\b", src))
names = re.findall(r"^theorem (\w+)", src, re.M)
print(len(names), "theorems")
Path("Audit.lean").write_text("import P370\n" + "".join("#print axioms P370." + n + "\n" for n in names))
PY
lake build 2>&1 | tail -3
lake env lean Audit.lean > axioms.log
python3 - <<'PY'
import re
from pathlib import Path
log = Path("axioms.log").read_text()
res = re.findall(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", log)
deps = sorted({a.strip() for _, v in res for a in v.split(",") if a.strip()})
print(len(res), "theorems audited; union of axioms used:", deps)
PY
lake env leanchecker P370 && echo "leanchecker: module replay OK"
lake env leanchecker --fresh P370 && echo "leanchecker --fresh: kernel replay OK"
