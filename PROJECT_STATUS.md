# PROJECT_STATUS.md — agentic-workflow-tutorial

**Last Updated**: 2026-04-15 (Sprint 1 closed; Sprint 2 opened)
**Current Sprint**: Sprint 2
**Sprint Goal**: Polish, browser-validate, and prepare for public learner use

---

## Project Health

| Area | Status | Notes |
|------|--------|-------|
| Requirements | 🟢 Green | REQ-0001, REQ-0002 Implemented; REQ-0003 needed for Appendix |
| Architecture | 🟢 Green | ARCH-001 Approved |
| Implementation | 🟢 Green | All Sprint 1 content committed and TL-approved |
| Tests / Validation | 🟡 Yellow | validate_slides.py OK; browser validation pending |
| Documentation | 🟡 Yellow | README.md has leftover boilerplate (Sprint 2 cleanup) |
| CI / Deployment | 🔴 Red | No CI pipeline yet (Sprint 2 backlog) |

---

## Sprint 2 Goal

**Polish, validate, and prepare for public learner use:**
- Manual browser validation of all 61 slides (AC-1, AC-6 from REQ-0001)
- README.md cleanup — remove starter-template boilerplate
- REQ-0003 — formal acceptance criteria for Appendix A–D content
- Stage 3 README — clarify pytest working directory
- (Optional P2) GitHub Actions CI for `validate_slides.py`

---

## Sprint 2 Backlog — Pending

### Documentation / Requirements
- [ ] [Prod-Mgr] Create REQ-0003: Appendix Content (Tools, Skills, Harnesses, MCPs)
- [ ] [Prog] Clean up README.md — remove starter-template FAQ, make tutorial-specific

### Implementation
- [ ] [Prog] Add pytest working-directory note to examples/03-single-agent/README.md (S2-03)
- [ ] [Prog] Add conftest.py or `sys.path` note so `pytest` works from any dir (S2-03 follow-up)

### QA
- [ ] [QA] Manual browser validation — all 61 slides (AC-1, AC-6 for REQ-0001) (S2-04)
- [ ] [QA] Add Playwright MCP config to project for automated browser testing (S2-04 follow-up)

### Tech Lead
- [!] [Tech-Lead] Sprint 2 code review (blocked — triggers at sprint end)

---

## Sprint History

### Sprint 1 — Core Presentation + Example Directories (2026-04-15)

**Verdict**: ✅ TL Conditional Approval — sprint closed

**Delivered**:
- index.html: 61-section reveal.js tutorial (5 stages + appendix A–D)
- examples/01–05: all tutorial stage directories with READMEs and supporting files
- scripts/validate_slides.py: file validator (exit 0)
- assets/css/custom.css: theme overrides
- README.md: tutorial quickstart
- REQ-0001, REQ-0002, ARCH-001, TP-REQ-0001, TP-REQ-0002

**One bug found + fixed by TL**: Stage 3 README missing intentional-failure warning (BUG-001)

---

## Agent Assignments

| Agent | Status | Current Task |
|-------|--------|--------------|
| Claude Manager | Idle | Sprint 1 complete |
| Product Manager | Ready | Create REQ-0003 for Appendix |
| Software Architect | Idle | ARCH-001 approved; no Sprint 2 arch work identified |
| Programmer | Ready | README cleanup + Stage 3 pytest note |
| QA Agent | Ready | Manual browser validation |
| Tech Lead | Blocked | Awaiting Sprint 2 completion |

---

## Key File Locations

| Artifact | Path |
|----------|------|
| Project objectives | `PROJECT.md` |
| Project config | `CLAUDE.md` |
| Sprint status | `PROJECT_STATUS.md` |
| Task tracker | `agents/todo.md` |
| Requirements | `agents/requirements/REQ-0001.md`, `REQ-0002.md` |
| Architecture | `agents/architecture/ARCH-001.md` |
| TL Sprint 1 review | `agents/reviews/code/TL-review-sprint1-2026-04-15.md` |
| Sprint 1 retro | `agents/session-logs/proj-mgr/sprint-1-retro-2026-04-15.md` |
| Agent workflow | `agents/workflow/agents.md` |
| Templates | `agents/templates/` |
