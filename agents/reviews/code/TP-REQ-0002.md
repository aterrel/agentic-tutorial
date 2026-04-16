# Test Plan — REQ-0002: Tutorial Example Stage Directories

**Author**: QA Agent
**Date**: 2026-04-15
**REQ Reference**: agents/requirements/REQ-0002.md
**Implementation**: commit 98d9384 ([Prog] Sprint 1: implement all tutorial content)

---

## Scope

Validation of all five `examples/` directories against the 7 acceptance criteria in REQ-0002.
Includes automated validation via `scripts/validate_slides.py` and manual content review.

---

## Test Environment

- Runtime: Shell (bash/zsh) + Python 3
- Test command: `python scripts/validate_slides.py`
- Manual: `ls examples/` and `cat examples/*/README.md`

---

## Test Cases

### Happy Path

| ID | Scenario | Steps | Expected Result |
|----|----------|-------|----------------|
| TC-001 | Validator exits 0 | `python scripts/validate_slides.py` | `OK (21 paths checked, all present)` with exit code 0 |
| TC-002 | Five example directories exist | `ls examples/` | Returns: `01-prompting  02-specification  03-single-agent  04-multi-agent  05-worktrees` |
| TC-003 | Stage 1 README is self-contained | Read `examples/01-prompting/README.md` | Contains: Learning Objectives, Prerequisites, Step-by-Step Instructions, Expected Output |
| TC-004 | Stage 2 starter files present | `ls examples/02-specification/` | Returns `README.md`, `PROJECT.md.starter`, `CLAUDE.md.starter` |
| TC-005 | Stage 3 task.md and starter code present | `ls examples/03-single-agent/` | Returns `README.md`, `task.md`, `starter-code/` |

### Error / Edge Cases

| ID | Scenario | Steps | Expected Result |
|----|----------|-------|----------------|
| TC-010 | Validator detects missing file | Temporarily rename a README.md, run validator | Exit 1 with `MISSING FILE: examples/XX-*/README.md` message |
| TC-011 | Validator detects empty file | Check `assets/img/.gitkeep` — it's empty but img/ is a placeholder | Validator does NOT check .gitkeep files; only real content files |
| TC-012 | setup.sh is executable | `ls -la examples/05-worktrees/setup.sh` | File has execute bit (`-rwxr-xr-x`) |
| TC-013 | No credentials in example files | `grep -r "api_key\|password\|ANTHROPIC" examples/` | No real credentials — only placeholder text |

### Edge Cases

| ID | Scenario | Steps | Expected Result |
|----|----------|-------|----------------|
| TC-020 | Stage 3 stub raises NotImplementedError | `cd examples/03-single-agent/starter-code && python -m pytest -v` | Tests FAIL with `NotImplementedError` — this is intentional (stub to be implemented by learner) |
| TC-021 | Each README references corresponding slide section | Read each README.md | Header contains `Slide reference: "Stage N..."` |

---

## Acceptance Criteria Coverage

| AC from REQ | Test Case(s) | Status |
|-------------|-------------|--------|
| AC-1: `ls examples/` returns exactly 5 dirs (01–05) | TC-002 | ✅ Verified |
| AC-2: `examples/01-prompting/README.md` — self-contained, learner can start immediately | TC-003 | Pending manual review |
| AC-3: `examples/02-specification/README.md` — learner produces a populated CLAUDE.md | TC-004 | Pending manual review |
| AC-4: `examples/03-single-agent/README.md` — learner runs autonomous Claude Code session | TC-005 | Pending manual review |
| AC-5: `examples/04-multi-agent/README.md` — learner observes sub-agent invocation | Manual review | Pending manual review |
| AC-6: `examples/05-worktrees/README.md` — learner creates worktree + runs two Claude instances | Manual review | Pending manual review |
| AC-7: `python scripts/validate_slides.py` exits 0 | TC-001 | ✅ Verified (exit 0, 21 paths) |

---

## Out of Scope

- End-to-end learner walkthrough (would require a fresh machine + Claude Code auth)
- Windows compatibility (not in scope for v1)

---

## Bugs Found

| Bug ID | Description | Severity | Status |
|--------|-------------|----------|--------|
| BUG-001 | Stage 3 tests intentionally fail (NotImplementedError stub) | Info | By design — document clearly in README |

---

## Notes for Tech Lead

- TC-020 (BUG-001): The Stage 3 `checklist_parser.py` stub raises `NotImplementedError` on purpose.
  The learner's task is to give Claude Code `task.md` and watch it implement the function.
  The README explains this clearly. Recommend adding an explicit note: "Tests will FAIL until
  you complete Stage 3 Step 3 — that's the point."
- REQ-0002-NF3 (completion time ≤ 30/45 min): Cannot be measured without a live learner.
  Recommend noting time estimates in each README (already done: "Estimated time: X–Y minutes").
