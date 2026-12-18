#!/usr/bin/env bash
set -euo pipefail
REPO="${1:-.}"
cd "$REPO"
echo "== Branches =="
git branch -a
echo
echo "== Commit history across all refs =="
git log --all --oneline --decorate --graph
echo
echo "== Files changed across all refs =="
git log --all --name-status --pretty=format:'commit %h %s'
echo
echo "== Deleted paths in history =="
git log --all --diff-filter=D --summary
echo
echo "Use: git show COMMIT:path/to/file"
echo "Use: git log --all --full-history -- path/to/file"
