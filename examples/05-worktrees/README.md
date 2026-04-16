# Stage 5: GitHub Worktrees + Parallel Agents

> **Slide reference**: "Stage 5 — GitHub Worktrees" in the main presentation

## Learning Objectives

By the end of this exercise you will:

1. Understand what a git worktree is and how it differs from a branch checkout
2. Have created two worktrees and run two Claude Code agents simultaneously
3. Know how to merge parallel workstreams without conflicts
4. Understand when worktrees are and aren't worth the overhead

## Prerequisites

- Completed Stage 4 (or comfortable with multi-agent sessions)
- Git >= 2.5: `git --version` (worktrees added in 2.5)
- Two terminal windows (or tmux/iTerm split panes)
- Claude Code CLI installed and authenticated

## Background

A git worktree is a separate directory that shares the same git repository.
Each worktree has its own branch and its own working files, but they share
the same `.git` directory and object store.

This means: two Claude Code sessions can run simultaneously, each in their own
worktree, without interfering with each other.

## Step-by-Step Instructions

### Step 1: Confirm you have a git repository

This tutorial directory should already be a git repo. Confirm:

```bash
git status
git log --oneline -3
```

### Step 2: Create two worktrees for parallel features

```bash
# From the tutorial root directory
git worktree add ../agentic-tutorial-feature-a feature/add-word-count
git worktree add ../agentic-tutorial-feature-b feature/add-line-count

# Verify both worktrees exist
git worktree list
```

You should see three entries: the main directory and two new worktrees.

### Step 3: Open two terminals

Open two terminal windows or panes. Navigate each to a different worktree:

**Terminal 1:**
```bash
cd ../agentic-tutorial-feature-a
ls   # Same files as main, but on branch feature/add-word-count
```

**Terminal 2:**
```bash
cd ../agentic-tutorial-feature-b
ls   # Same files as main, but on branch feature/add-line-count
```

### Step 4: Start both agents simultaneously

**Terminal 1** — Feature A agent:
```bash
claude "Add a word_count(text: str) -> int function to
        examples/03-single-agent/starter-code/checklist_parser.py.
        It should count the total number of words across all checklist items
        (both done and pending).
        Add tests for it in starter-code/test_checklist.py.
        Run the tests. Commit when passing. Branch: feature/add-word-count."
```

**Terminal 2** — Feature B agent (start immediately, don't wait for A to finish):
```bash
claude "Add a line_count(text: str) -> int function to
        examples/03-single-agent/starter-code/checklist_parser.py.
        It should count the total number of checklist items (done + pending).
        Add tests for it in starter-code/test_checklist.py.
        Run the tests. Commit when passing. Branch: feature/add-line-count."
```

Both agents are now running in parallel in isolated directories.

### Step 5: Watch both agents work

Observe that:
- Agent A and Agent B read and edit the same relative file paths
- Their changes don't affect each other (different directories)
- You can switch between terminals to monitor progress

This is the key benefit: **wall-clock time** drops significantly because both
tasks complete in parallel instead of sequentially.

### Step 6: Merge both features into main

When both agents have committed their work:

```bash
# Go back to main
cd /path/to/agentic-tutorial  # original directory

# Merge Feature A
git merge feature/add-word-count

# Merge Feature B (may need conflict resolution if they edited the same lines)
git merge feature/add-line-count

# If there are conflicts:
# git status — see which files conflict
# Edit the conflict markers manually
# git add <resolved files>
# git commit
```

### Step 7: Clean up worktrees

```bash
git worktree remove ../agentic-tutorial-feature-a
git worktree remove ../agentic-tutorial-feature-b
git branch -d feature/add-word-count
git branch -d feature/add-line-count
```

### Step 8: Reflect

Answer these questions:
1. How much total time did the two-feature implementation take? Compare to doing them sequentially.
2. Were there merge conflicts? What caused them?
3. What tasks are good candidates for parallelization? (Independent work, no shared files)
4. What tasks are bad candidates? (Shared data model changes, shared test fixtures)

## Expected Output

- `git worktree list` showed three active worktrees during the exercise
- Both features were implemented and committed in parallel
- Both branches merged into main (with or without conflict resolution)
- Worktrees cleaned up

## When to Use Worktrees

**Good fit:**
- Independent features with no shared file changes
- Running QA tests while the next feature is already being implemented
- Comparing two architectural approaches before choosing one

**Not worth it:**
- Tasks that share core files (models, schemas, config)
- Short tasks (< 30 minutes) — setup overhead isn't justified
- When you need to review each step before starting the next

## What's Next?

You've completed all five stages. Return to the presentation:

```bash
cd /path/to/agentic-tutorial
python -m http.server 8080
# Open http://localhost:8080 → navigate to Conclusion
```
