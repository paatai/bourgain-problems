#!/usr/bin/env bash
# Mirror the repo into the persistent bot store as single files (the store filesystem is slow with many
# small files and does not support directory renames): git bundle, tarball of HEAD, and key status files.
# Restore: git clone /cursor/stores/bot/bourgain72/repo.bundle bourgain72
set -euo pipefail
REPO=/agent/repos/bourgain72
DEST=/cursor/stores/bot/bourgain72
mkdir -p "$DEST"
cd "$REPO"
git bundle create /tmp/bourgain72.bundle --all >/dev/null 2>&1
git archive --format=tar.gz -o /tmp/bourgain72-tree.tar.gz HEAD
cp /tmp/bourgain72.bundle "$DEST/repo.bundle"
cp /tmp/bourgain72-tree.tar.gz "$DEST/tree.tar.gz"
for f in STATE.md PROGRESS.md; do cp "$REPO/$f" "$DEST/$f" 2>/dev/null || true; done
date -u +"%Y-%m-%dT%H:%M:%SZ $(git rev-parse --short HEAD 2>/dev/null)" > "$DEST/LAST_SYNC"
echo "synced to $DEST at $(cat "$DEST/LAST_SYNC")"
