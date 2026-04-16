# Stage 3: Single Agent

> **Slide reference**: "Stage 3 — Single Agent" in the main presentation

## Learning Objectives

By the end of this exercise you will:

1. Understand the `task.md` pattern for giving Claude Code a structured task
2. Have watched Claude Code read files, write code, run tests, and fix failures autonomously
3. Know how to evaluate the output (review the diff, not the transcript)
4. Know when to intervene vs. let Claude keep running

## Prerequisites

- Completed Stage 2 (or have a project with a CLAUDE.md)
- Claude Code CLI installed and authenticated

## What You'll Build

You'll give Claude Code a task to implement a small Python utility:
a function that parses a markdown checklist and returns the done/undone items.

The starter code in `starter-code/` gives Claude a context to work in.
The `task.md` defines exactly what to build and how to know when it's done.

> **Note**: If you run `pytest starter-code/test_checklist.py` right now, the tests will
> **intentionally fail** with `NotImplementedError`. That's the point — the starter code
> is a stub. Your job (via Claude Code in Step 3) is to implement it. The tests tell you
> when you're done.

## Step-by-Step Instructions

### Step 1: Read the task document

```bash
cat task.md
```

Notice the structure:
- **Context**: what files Claude should read first
- **Your Task**: numbered, specific deliverables
- **Done When**: checkboxes that define acceptance criteria

This is the single most important pattern in this tutorial. A well-written
task.md turns a vague request into a contract.

### Step 2: Read the starter code

```bash
ls starter-code/
cat starter-code/checklist_parser.py    # Stub to implement
cat starter-code/test_checklist.py      # Tests to pass
```

Claude will read these files automatically — you don't paste them.

### Step 3: Give Claude the task

```bash
cd examples/03-single-agent
claude "Read task.md and execute it."
```

Then watch. Don't intervene unless Claude gets stuck.

> **Working directory note**: `test_checklist.py` imports `checklist_parser` by bare name,
> so `pytest` must run from the `starter-code/` directory to find the module. If you run
> tests manually, use:
> ```bash
> cd starter-code && python -m pytest -v
> ```
> Claude handles this automatically when invoked from `examples/03-single-agent/`.

**What to observe:**
- Claude reads `task.md` (uses Read tool)
- Claude reads the starter code (uses Read tool)
- Claude writes the implementation (uses Edit/Write tool)
- Claude runs the tests (uses Bash tool)
- If tests fail, Claude reads the error and fixes the code
- Claude stops when all tests pass

### Step 4: Review the diff

When Claude finishes, look at what changed:

```bash
git diff
```

You're reviewing a diff, not a conversation transcript. Ask yourself:
- Does the implementation match what `task.md` asked for?
- Are the tests comprehensive?
- Would you accept this in a PR from a human developer?

### Step 5: Request a change

Try asking Claude to change something about the result:

```
"The function currently returns a dict. Change it to return a named tuple
with fields 'done' and 'pending'. Update the tests to match."
```

This demonstrates how to guide an agent that's already done significant work
without starting over.

## Expected Output

- `starter-code/checklist_parser.py` is implemented (no longer a stub)
- `pytest starter-code/test_checklist.py` exits 0
- You observed Claude iterating on its own (no manual intervention needed)
- You reviewed and can explain the diff

## What's Next?

Move to **Stage 4: Multi-Agent** to see how to orchestrate multiple specialized
agents for a larger task.

```bash
cd ../04-multi-agent
cat README.md
```
