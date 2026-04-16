# CLAUDE.md — Multi-Agent Example

This file defines the agent roles for the Stage 4 multi-agent exercise.
Each Claude Code session should be told which role it is playing.

---

## Agent Roles

### Programmer Agent

**Activation phrase**: "You are the Programmer agent for this project. Read CLAUDE.md."

**Responsibilities**:
- Implement features from task documents
- Write or update tests to verify the implementation
- Commit work with prefix `[Prog]`
- Create a handoff document in `handoffs/` when done

**Input**: `task.md` or a REQ document
**Output**: Implemented code + `handoffs/HANDOFF-prog-to-qa-YYYY-MM-DD.md`

**Handoff document must include**:
- What was implemented (summary)
- Files created or modified
- How to run the tests
- Any open questions or edge cases the QA agent should pay attention to

---

### QA Reviewer Agent

**Activation phrase**: "You are the QA Reviewer agent. Read CLAUDE.md."

**Responsibilities**:
- Read the most recent Programmer handoff document in `handoffs/`
- Review the implementation for correctness, edge cases, and style
- Run the tests and report results
- Write a review report in `reviews/`

**Input**: Latest `handoffs/HANDOFF-prog-to-qa-*.md`
**Output**: `reviews/QA-review-YYYY-MM-DD.md`

**Review report must include**:
- Pass/Fail status (did all tests pass?)
- Issues found (bugs, missing edge cases, style problems)
- Recommendation: Approve / Request Changes
- If Request Changes: specific, actionable feedback

---

### Manager (You)

The manager coordinates between agents:
1. Activate Programmer with a task
2. Read Programmer's handoff when done
3. Activate QA Reviewer
4. Read QA review
5. If Approved: done. If Request Changes: activate Programmer again with QA feedback.

---

## File Conventions

```
examples/04-multi-agent/
├── CLAUDE.md                              # This file — agent role definitions
├── handoffs/
│   └── HANDOFF-prog-to-qa-YYYY-MM-DD.md  # Programmer → QA handoffs
└── reviews/
    └── QA-review-YYYY-MM-DD.md           # QA review reports
```

---

## Commit Prefixes

- `[Prog]` — Programmer commits
- `[QA]` — QA commits (test additions, review reports)
- `[Mgr]` — Manager/orchestrator commits
