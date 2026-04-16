# agents/todo.md — agentic-workflow-tutorial Task Tracker

## Sprint 1 — Core Presentation + Example Directories (2026-04-15 → 2026-04-29)

### Product Manager
- [x] [Prod-Mgr] Review and refine REQ-0001: Interactive Presentation
- [x] [Prod-Mgr] Review and refine REQ-0002: Tutorial Example Stage Directories
- [x] [Prod-Mgr] Confirm slide stage count and naming with user (5 stages confirmed)

### Software Architect
- [x] [Arch] Review ARCH-001 and sign off
- [ ] [Arch] Create ARCH-002: Slide Content Structure (if Programmer encounters complexity)
- [x] [Arch] ARCH-001: Overall System Architecture (created by Claude Manager — bootstrap)

### Programmer
- [x] [Prog] Read ARCH-001 and HANDOFF-arch-to-prog-all-reqs-2026-04-15.md first
- [x] [Prog] Create `index.html` with reveal.js CDN skeleton (single working slide)
- [x] [Prog] Create slides inline in index.html with all stage sections (00–05 + conclusion)
- [x] [Prog] Populate slides with content: title, overview, per-stage concept + try-it slides
- [x] [Prog] Create `examples/01-prompting/` — README.md + prompts/01-basic-ask.md + 02-iterate.md
- [x] [Prog] Create `examples/02-specification/` — README.md + PROJECT.md.starter + CLAUDE.md.starter
- [x] [Prog] Create `examples/03-single-agent/` — README.md + task.md + starter-code/
- [x] [Prog] Create `examples/04-multi-agent/` — README.md + CLAUDE.md
- [x] [Prog] Create `examples/05-worktrees/` — README.md + setup.sh
- [x] [Prog] Create `assets/css/custom.css` and `assets/img/` placeholder
- [x] [Prog] Create `scripts/validate_slides.py` (stdlib only, exits 0 — confirmed)
- [x] [Prog] Create root `README.md` with setup instructions (http.server note)

### QA Agent
- [x] [QA] Write test plan for REQ-0001 (presentation navigation and display) → TP-REQ-0001.md
- [x] [QA] Write test plan for REQ-0002 (example directory completeness) → TP-REQ-0002.md
- [ ] [QA] Manual browser validation of all slides (http.server running — unblocked)
- [ ] [QA] Follow each examples/NN-*/README.md end-to-end (future session)
- [x] [QA] Run `python scripts/validate_slides.py` — exit 0 confirmed (21 paths)
- [x] [Prog] Add Appendix A–D to index.html (Tools, Skills, Harnesses, MCPs) — bf0668d

### Tech Lead
- [x] [Tech-Lead] Sprint 1 code review — Conditional Approval (BUG-001 fixed in-session)

---

## Backlog (Future Sprints)

- [ ] [Prod-Mgr] REQ-0003: Speaker notes quality review and expansion
- [ ] [Prog] Add `assets/img/` diagrams for multi-agent and worktree stages
- [ ] [Prog] Add GitHub Actions workflow to validate examples on PR
- [ ] [Prog] Optional: export presentation to PDF via reveal.js print mode
- [ ] [Prog] Optional: publish to GitHub Pages
- [ ] [QA] Accessibility audit (keyboard navigation, color contrast)

---

## Completed (Sprint 0 — Bootstrap)

- [x] [Claude-Mgr] Bootstrap initialization complete
- [x] [Claude-Mgr] CLAUDE.md generated from PROJECT.md
- [x] [Claude-Mgr] PROJECT_STATUS.md created (Sprint 1 defined)
- [x] [Claude-Mgr] agents/todo.md created (this file)
- [x] [Claude-Mgr] REQ-0001: Interactive Presentation created
- [x] [Claude-Mgr] REQ-0002: Tutorial Example Stage Directories created
- [x] [Claude-Mgr] ARCH-001: Overall System Architecture created
- [x] [Claude-Mgr] HANDOFF-arch-to-prog-all-reqs-2026-04-15.md created
- [x] [Claude-Mgr] Session log 2026-04-15-001.md created
