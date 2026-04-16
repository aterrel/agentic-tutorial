# Test Plan — REQ-0001: Interactive Presentation (reveal.js Slide Deck)

**Author**: QA Agent
**Date**: 2026-04-15
**REQ Reference**: agents/requirements/REQ-0001.md
**Implementation**: commit 98d9384 ([Prog] Sprint 1: implement all tutorial content)

---

## Scope

Manual validation of the reveal.js presentation (`index.html`) against all 7 acceptance
criteria in REQ-0001. Also covers non-functional requirements NFR-1 (load time) and NFR-2
(no credentials).

---

## Test Environment

- Runtime: Browser (Chrome/Firefox/Safari)
- Server: `python -m http.server 8080`
- URL: `http://localhost:8080`
- Test command: Manual browser walkthrough (no automated browser tests in v1)

---

## Test Cases

### Happy Path

| ID | Scenario | Steps | Expected Result |
|----|----------|-------|----------------|
| TC-001 | Presentation loads from HTTP server | 1. Run `python -m http.server 8080` 2. Open `http://localhost:8080` | Page loads, reveal.js controls visible (arrows bottom-right), no console errors |
| TC-002 | Forward/backward keyboard navigation | 1. Load presentation 2. Press → repeatedly | Slides advance through all 5 stage sections; press ← to go back |
| TC-003 | Speaker notes open | 1. Navigate to any concept slide 2. Press `S` | Speaker notes popup appears with explanatory text |
| TC-004 | Try It link exists on stage slides | 1. Navigate to "Try It" slide for each stage | Each slide contains a `cd examples/NN-*` code block or link |
| TC-005 | Syntax highlighting visible | 1. Navigate to code slides in each stage | Code blocks render with syntax highlighting (colored tokens) |

### Error / Edge Cases

| ID | Scenario | Steps | Expected Result |
|----|----------|-------|----------------|
| TC-010 | file:// warning | 1. Open index.html directly (no server) | Slides still render; note any broken behavior — confirm this is the documented gotcha |
| TC-011 | Narrow viewport | 1. Resize browser to 768px wide | Slides should scale; no horizontal scrollbar at 1280×800 |
| TC-012 | Overview mode | 1. Press `O` | Grid overview of all slides appears |
| TC-013 | Stage 5 diagram visible | 1. Navigate to Stage 5 worktree diagram slide | ASCII art diagram is readable; explains parallel execution |
| TC-014 | No credentials in any slide | 1. View source / search for common credential patterns | `grep -i "api_key\|password\|token\|secret" index.html` returns nothing sensitive |

### Edge Cases

| ID | Scenario | Steps | Expected Result |
|----|----------|-------|----------------|
| TC-020 | First and last slide reachable | 1. Navigate to first slide 2. Hold → until last slide | Both extremes reachable; arrows disabled at boundaries |
| TC-021 | Mobile-friendly at 375px | 1. Chrome DevTools → iPhone SE viewport | Slides scale; text readable without horizontal scroll |

---

## Acceptance Criteria Coverage

| AC from REQ | Test Case(s) | Status |
|-------------|-------------|--------|
| AC-1: Opens in Chrome/Firefox/Safari, reveal.js controls visible | TC-001 | Pending manual |
| AC-2: Navigate through 5+ stage sections with arrow keys | TC-002 | Pending manual |
| AC-3: Press `S` → speaker notes popup with text | TC-003 | Pending manual |
| AC-4: "Try It" link on each stage slide → path to examples/NN-*/ | TC-004 | Pending manual |
| AC-5: Syntax-highlighted code block on at least one slide per stage | TC-005 | Pending manual |
| AC-6: 1280×800 with no horizontal scroll or overlapping elements | TC-011 | Pending manual |
| AC-7: Stage 5 slide includes visual diagram of parallel worktrees | TC-013 | Pending manual |

---

## Out of Scope

- Automated browser tests (Playwright) — future sprint backlog
- Load time measurement (NFR-1) — CDN performance varies; manual observation only
- PDF export — out of scope for v1

---

## Bugs Found

None yet — pending manual browser validation.

| Bug ID | Description | Severity | Status |
|--------|-------------|----------|--------|
| (none) | | | |

---

## Notes for Tech Lead

- TC-010 (file:// behavior): The README.md documents the http.server requirement. Confirm
  that the slides at minimum render the title slide even without a server (progressive
  degradation acceptable).
- Stage 3 `starter-code/checklist_parser.py` has a `raise NotImplementedError` stub —
  this is intentional. The learner's Claude Code session implements it. Not a bug.
