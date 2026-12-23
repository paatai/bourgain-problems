#!/usr/bin/env bash
# Install the two Lean dependencies from their pinned CRX source tree.
set -euo pipefail
cd "$(dirname "$0")"
rev=5963ea671c48632623a740ffb9e18551007b6729
if [[ -e vendor || -L vendor ]]; then
  echo 'vendor already exists. Run bash verify.sh to check its contents.' >&2
  exit 1
fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git init -q "$tmp/src"
git -C "$tmp/src" fetch -q --depth=1 https://github.com/max-otc/crx-erdos-782.git "$rev"
git -C "$tmp/src" checkout -q --detach "$rev"
git -C "$tmp/src" apply --unidiff-zero < mathlib-435.patch
mkdir "$tmp/vendor"
mv "$tmp/src"/{Access.lean,OAI} "$tmp/vendor/"
mv "$tmp/src/LICENSE" "$tmp/vendor/CRX-LICENSE"
mv "$tmp/vendor/OAI/SHA256SUMS" "$tmp/vendor/OAI/SHA256SUMS.upstream"
(cd "$tmp/vendor" && LC_ALL=C find OAI -name '*.lean' -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > OAI/SHA256SUMS)
bash check-deps.sh "$tmp/vendor"
mv "$tmp/vendor" vendor
