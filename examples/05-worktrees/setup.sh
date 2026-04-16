#!/usr/bin/env bash
# setup.sh — Create worktrees for the Stage 5 parallel agent exercise
#
# Run from the tutorial root directory:
#   bash examples/05-worktrees/setup.sh
#
# Cleanup when done:
#   bash examples/05-worktrees/setup.sh --cleanup

set -euo pipefail

REPO_ROOT="$(git rev-parse --show-toplevel)"
PARENT_DIR="$(dirname "$REPO_ROOT")"
REPO_NAME="$(basename "$REPO_ROOT")"

WORKTREE_A="${PARENT_DIR}/${REPO_NAME}-feature-a"
WORKTREE_B="${PARENT_DIR}/${REPO_NAME}-feature-b"
BRANCH_A="feature/add-word-count"
BRANCH_B="feature/add-line-count"

if [[ "${1:-}" == "--cleanup" ]]; then
  echo "Cleaning up worktrees..."
  git worktree remove --force "$WORKTREE_A" 2>/dev/null || true
  git worktree remove --force "$WORKTREE_B" 2>/dev/null || true
  git branch -d "$BRANCH_A" 2>/dev/null || true
  git branch -d "$BRANCH_B" 2>/dev/null || true
  echo "Done. Worktrees and branches removed."
  exit 0
fi

echo "Creating worktrees for parallel agent exercise..."
echo ""

git worktree add "$WORKTREE_A" -b "$BRANCH_A"
git worktree add "$WORKTREE_B" -b "$BRANCH_B"

echo ""
echo "Created:"
echo "  Worktree A: $WORKTREE_A  (branch: $BRANCH_A)"
echo "  Worktree B: $WORKTREE_B  (branch: $BRANCH_B)"
echo ""
echo "Next steps:"
echo "  Terminal 1: cd $WORKTREE_A && claude '<feature A task>'"
echo "  Terminal 2: cd $WORKTREE_B && claude '<feature B task>'"
echo ""
echo "See examples/05-worktrees/README.md for the full task descriptions."
echo ""
echo "When done: bash examples/05-worktrees/setup.sh --cleanup"
