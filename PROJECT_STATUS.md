# PROJECT_STATUS.md — agentic-workflow-tutorial

**Last Updated**: 2026-04-15 (updated by /go)
**Current Sprint**: Sprint 1
**Sprint Goal**: Build the core reveal.js presentation skeleton and Stage 1–3 example directories end-to-end

---

## Project Health

| Area | Status | Notes |
|------|--------|-------|
| Requirements | 🟢 Green | REQ-0001, REQ-0002 Active; test plans written |
| Architecture | 🟢 Green | ARCH-001 Approved |
| Implementation | 🟢 Green | index.html + all 5 examples + validator complete |
| Tests / Validation | 🟡 Yellow | validate_slides.py OK (21/21); browser validation pending |
| Documentation | 🟢 Green | CLAUDE.md, REQ docs, ARCH docs, test plans, README.md |
| CI / Deployment | 🔴 Red | No CI pipeline (future sprint) |

---

## Sprint 1 Goal

**Make the core tutorial loop work end-to-end:**
- `index.html` opens in a browser and displays a working reveal.js presentation
- Stages 1–3 example directories exist with `README.md` and starter code
- Navigation between slides and example references works

---

## Sprint Backlog — Pending

### Documentation / Requirements
- [x] [Claude-Mgr] Create REQ-0001: Interactive Presentation (reveal.js)
- [x] [Claude-Mgr] Create REQ-0002: Example Stage Directories
- [ ] [Prod-Mgr] Refine acceptance criteria for REQ-0001 and REQ-0002 with user

### Architecture
- [x] [Claude-Mgr] Create ARCH-001: Overall System Architecture
- [ ] [Arch] ARCH-001 review and sign-off
- [ ] [Arch] Create ARCH-002: Slide Content Structure (if complexity warrants it)

### Implementation
- [ ] [Prog] Create `index.html` with reveal.js CDN setup
- [ ] [Prog] Create `slides/` directory with Stage 1–5 slide fragments
- [ ] [Prog] Create `examples/01-prompting/` with README and starter files
- [ ] [Prog] Create `examples/02-specification/` with README and starter files
- [ ] [Prog] Create `examples/03-single-agent/` with README and starter files
- [ ] [Prog] Create `examples/04-multi-agent/` with README and starter files
- [ ] [Prog] Create `examples/05-worktrees/` with README and starter files
- [ ] [Prog] Create `scripts/validate_slides.py`
- [ ] [Prog] Create `assets/css/` and `assets/img/` directories

### QA
- [ ] [QA] Write test plans for REQ-0001, REQ-0002
- [!] [QA] Manual browser validation (blocked — await Programmer)
- [!] [QA] Validate all example directories have required files (blocked — await Programmer)

### Tech Lead
- [!] [Tech-Lead] Sprint 1 code review (blocked — triggers at sprint end)

---

## Sprint Backlog — Completed

- [x] [Claude-Mgr] Bootstrap initialization
- [x] [Claude-Mgr] CLAUDE.md generated
- [x] [Claude-Mgr] PROJECT_STATUS.md created
- [x] [Claude-Mgr] agents/todo.md created
- [x] [Claude-Mgr] REQ-0001 created
- [x] [Claude-Mgr] REQ-0002 created
- [x] [Claude-Mgr] ARCH-001 created
- [x] [Claude-Mgr] Arch → Programmer handoff created
- [x] [Prod-Mgr] REQ-0001, REQ-0002 reviewed
- [x] [Arch] ARCH-001 approved
- [x] [Prog] index.html — reveal.js presentation (5 stages, 20+ slides, speaker notes)
- [x] [Prog] All 5 examples/ directories with READMEs and supporting files
- [x] [Prog] scripts/validate_slides.py — exit 0 (21 paths)
- [x] [Prog] assets/css/custom.css, README.md
- [x] [QA] TP-REQ-0001.md — 14 test cases for presentation
- [x] [QA] TP-REQ-0002.md — 11 test cases for example directories
- [x] [QA] validate_slides.py confirmed exit 0

---

## Agent Assignments

| Agent | Status | Current Task |
|-------|--------|--------------|
| Claude Manager | Done | Bootstrap complete |
| Product Manager | Done | REQ-0001, REQ-0002 reviewed |
| Software Architect | Done | ARCH-001 approved |
| Programmer | Done | All Sprint 1 implementation committed |
| QA Agent | Done | Test plans written; browser validation pending (user) |
| Tech Lead | Ready | Sprint 1 code review — activate on next /go |

---

## Key File Locations

| Artifact | Path |
|----------|------|
| Project objectives | `PROJECT.md` |
| Project config for Claude | `CLAUDE.md` |
| Sprint status (this file) | `PROJECT_STATUS.md` |
| Task tracker | `agents/todo.md` |
| Requirements | `agents/requirements/REQ-0001.md`, `REQ-0002.md` |
| Architecture | `agents/architecture/ARCH-001.md` |
| Handoff (Arch→Prog) | `agents/handoffs/HANDOFF-arch-to-prog-all-reqs-2026-04-15.md` |
| Session log | `agents/session-logs/claude-manager/2026-04-15-001.md` |
| Agent workflow definition | `agents/workflow/agents.md` |
| Templates | `agents/templates/` |
