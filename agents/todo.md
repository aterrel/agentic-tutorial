# agents/todo.md — agentic-workflow-tutorial Task Tracker

## Sprint 3 — CI + Diagrams + Publishing (2026-04-16 → )

### Programmer
- [ ] [Prog] Add GitHub Actions CI for validate_slides.py (S2-05)
- [ ] [Prog] Add `assets/img/` diagrams for multi-agent and worktree stages
- [ ] [Prog] Optional: export presentation to PDF via reveal.js print mode
- [ ] [Prog] Optional: publish to GitHub Pages

### QA Agent
- [ ] [QA] Accessibility audit (keyboard navigation, color contrast)

### Product Manager
- [ ] [Prod-Mgr] REQ-0004: Speaker notes quality expansion

### Tech Lead
- [!] [Tech-Lead] Sprint 3 code review (blocked — triggers at sprint end)

---

## Completed — Sprint 2 (2026-04-15 → 2026-04-16)

## Sprint 2 — Polish + Browser Validation (2026-04-15 → 2026-04-16)

### Product Manager
- [x] [Prod-Mgr] Create REQ-0003: Appendix Content (Tools, Skills, Harnesses, MCPs)

### Software Architect
- (No Sprint 2 arch tasks identified — ARCH-001 covers static site fully)

### Programmer
- [x] [Prog] Clean up README.md — remove starter-template boilerplate (S2-01)
- [x] [Prog] Add pytest working-directory note to examples/03-single-agent/README.md (S2-03)

### QA Agent
- [x] [QA] Manual browser validation — all 50 slides, AC-1 and AC-6 from REQ-0001 (S2-04)
- [x] [QA] (P2) Playwright MCP used for automated browser testing (S2-04 follow-up)

### Tech Lead
- [x] [Tech-Lead] Sprint 2 code review — Approved (2026-04-16)

---

## Backlog (Future Sprints)

- [ ] [Prog] Add GitHub Actions CI for validate_slides.py (S2-05)
- [ ] [Prog] Add `assets/img/` diagrams for multi-agent and worktree stages
- [ ] [Prog] Optional: export presentation to PDF via reveal.js print mode
- [ ] [Prog] Optional: publish to GitHub Pages
- [ ] [QA] Accessibility audit (keyboard navigation, color contrast)
- [ ] [Prod-Mgr] REQ-0004: Speaker notes quality expansion

---

## Completed — Sprint 1 (2026-04-15)

### Product Manager
- [x] [Prod-Mgr] Review and refine REQ-0001: Interactive Presentation
- [x] [Prod-Mgr] Review and refine REQ-0002: Tutorial Example Stage Directories
- [x] [Prod-Mgr] Confirm slide stage count and naming (5 stages confirmed)

### Software Architect
- [x] [Arch] ARCH-001: Overall System Architecture (bootstrap)
- [x] [Arch] Review ARCH-001 and sign off

### Programmer
- [x] [Prog] Read ARCH-001 + handoff
- [x] [Prog] Create index.html — reveal.js presentation (61 sections, 50 speaker notes)
- [x] [Prog] Populate slides: title, 5 stages, conclusion, Appendix A–D
- [x] [Prog] Create examples/01-prompting/ — README + 2 prompt files
- [x] [Prog] Create examples/02-specification/ — README + PROJECT.md.starter + CLAUDE.md.starter
- [x] [Prog] Create examples/03-single-agent/ — README + task.md + stub + 7 tests
- [x] [Prog] Create examples/04-multi-agent/ — README + CLAUDE.md (2 agent roles)
- [x] [Prog] Create examples/05-worktrees/ — README + setup.sh
- [x] [Prog] Create assets/css/custom.css + assets/img/ placeholder
- [x] [Prog] Create scripts/validate_slides.py (exit 0 confirmed, 21 paths)
- [x] [Prog] Update README.md with tutorial quickstart

### QA Agent
- [x] [QA] Write test plan TP-REQ-0001 (14 test cases, presentation)
- [x] [QA] Write test plan TP-REQ-0002 (11 test cases, example dirs)
- [x] [QA] Run validate_slides.py — exit 0 (21/21 paths)

### Tech Lead
- [x] [Tech-Lead] Sprint 1 code review — Conditional Approval (BUG-001 fixed in-session)

## Completed — Sprint 0 (Bootstrap)

- [x] [Claude-Mgr] Bootstrap initialization, CLAUDE.md, PROJECT_STATUS.md, todo.md
- [x] [Claude-Mgr] REQ-0001, REQ-0002, ARCH-001
- [x] [Claude-Mgr] HANDOFF-arch-to-prog, session log
