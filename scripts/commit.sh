#!/usr/bin/env bash
# Commit staged changes via git plumbing without extra trailers.
set -euo pipefail
msg_file=$(mktemp)
printf '%s\n' "$@" > "$msg_file"
tree=$(git write-tree)
commit=$(git commit-tree "$tree" -p HEAD -F "$msg_file")
git reset --soft "$commit"
rm -f "$msg_file"
git log -1 --format=%B
