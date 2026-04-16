# Stage 4: Multi-Agent Orchestration

> **Slide reference**: "Stage 4 — Multi-Agent Orchestration" in the main presentation

## Learning Objectives

By the end of this exercise you will:

1. Understand how a manager agent coordinates specialized sub-agents
2. Have watched the Agent tool spawn a sub-agent and collect its result
3. Know how handoff documents work between agents
4. Understand the role-based agent pattern (Programmer, QA, Tech Lead)

## Prerequisites

- Completed Stage 3 (or comfortable with single-agent sessions)
- Claude Code CLI installed and authenticated
- The `starter-code/` from Stage 3 (we'll build on it)

## Background

In Stage 3, you gave Claude a single task and let it run. In Stage 4, you give Claude
a *manager role* — its job is to break a larger task into pieces and delegate each piece
to a specialized sub-agent.

The sub-agents communicate via **handoff documents**: Markdown files that describe
what was done and what the next agent needs to do. This is the same pattern this
tutorial's own `/bootstrap` and `/go` commands use.

## Step-by-Step Instructions

### Step 1: Read the CLAUDE.md for this example

```bash
cat CLAUDE.md
```

This defines two agent roles:
- **Programmer**: implements features
- **QA Reviewer**: reviews the implementation and writes a report

The manager (you, via Claude) coordinates between them.

### Step 2: Activate the Programmer sub-agent

Open a Claude Code session and give it the Programmer role:

```bash
claude "You are the Programmer agent for this project. Read CLAUDE.md.
        Your task: implement parse_checklist in
        ../03-single-agent/starter-code/checklist_parser.py.
        Read task.md in ../03-single-agent/ for requirements.
        When done, create a handoff document at
        handoffs/HANDOFF-prog-to-qa-$(date +%Y-%m-%d).md
        summarizing what you implemented and what the QA agent should verify."
```

Watch Claude implement the feature AND write the handoff document.

### Step 3: Activate the QA Reviewer sub-agent

In a new Claude Code session (or continue the same one), activate the QA role:

```bash
claude "You are the QA Reviewer agent. Read CLAUDE.md.
        Read the most recent handoff document in handoffs/.
        Review the implementation in ../03-single-agent/starter-code/checklist_parser.py.
        Run the tests: cd ../03-single-agent/starter-code && python -m pytest -v.
        Write a review report at reviews/QA-review-$(date +%Y-%m-%d).md
        with: pass/fail status, any issues found, and your recommendation."
```

### Step 4: Act as the Tech Lead (manager)

Read both the handoff and the QA review:

```bash
ls handoffs/
ls reviews/
cat handoffs/*.md
cat reviews/*.md
```

Decide: does the QA review approve the implementation? If it flags issues,
activate the Programmer again with the QA feedback.

This review-fix loop is the core of the multi-agent workflow.

### Step 5: Observe the Agent tool directly (advanced)

For a more explicit look at sub-agent invocation, try this prompt:

```bash
claude "Use the Agent tool to spawn a sub-agent that reads
        ../03-single-agent/starter-code/checklist_parser.py
        and writes a one-paragraph code review to reviews/agent-tool-demo.md.
        Report back what the sub-agent found."
```

This shows the Agent tool in action — the manager spawns a sub-agent and
receives its result as a tool response.

## Expected Output

- `handoffs/HANDOFF-prog-to-qa-*.md` exists (Programmer handoff)
- `reviews/QA-review-*.md` exists (QA review)
- You can trace the information flow: task → implementation → handoff → review → decision
- You understand the difference between a manager agent and a sub-agent

## What's Next?

Move to **Stage 5: Worktrees** to run multiple agents in parallel on isolated branches.

```bash
cd ../05-worktrees
cat README.md
```
