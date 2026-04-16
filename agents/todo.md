# agents/todo.md — agentic-workflow-tutorial Task Tracker

## Sprint 1 — Core Presentation + Example Directories (2026-04-15 → 2026-04-29)

### Product Manager
- [ ] [Prod-Mgr] Review and refine REQ-0001: Interactive Presentation
- [ ] [Prod-Mgr] Review and refine REQ-0002: Tutorial Example Stage Directories
- [ ] [Prod-Mgr] Confirm slide stage count and naming with user

### Software Architect
- [ ] [Arch] Review ARCH-001 and sign off
- [ ] [Arch] Create ARCH-002: Slide Content Structure (if Programmer encounters complexity)
- [x] [Arch] ARCH-001: Overall System Architecture (created by Claude Manager — bootstrap)

### Programmer
- [!] [Prog] Read ARCH-001 and HANDOFF-arch-to-prog-all-reqs-2026-04-15.md first (blocked — await Arch sign-off, but can begin)
- [ ] [Prog] Create `index.html` with reveal.js CDN skeleton (single working slide)
- [ ] [Prog] Create `slides/` directory with all 7 slide fragment files (00–05, 99)
- [ ] [Prog] Populate slides with content: title, overview, per-stage concept + try-it slides
- [ ] [Prog] Create `examples/01-prompting/` — README.md + prompts/01-basic-ask.md + 02-iterate.md
- [ ] [Prog] Create `examples/02-specification/` — README.md + PROJECT.md.starter + CLAUDE.md.starter
- [ ] [Prog] Create `examples/03-single-agent/` — README.md + task.md + starter-code/
- [ ] [Prog] Create `examples/04-multi-agent/` — README.md + CLAUDE.md
- [ ] [Prog] Create `examples/05-worktrees/` — README.md + setup.sh
- [ ] [Prog] Create `assets/css/custom.css` and `assets/img/` placeholder
- [ ] [Prog] Create `scripts/validate_slides.py` (stdlib only, exits 0 on success)
- [ ] [Prog] Create root `README.md` with setup instructions (http.server note)

### QA Agent
- [ ] [QA] Write test plan for REQ-0001 (presentation navigation and display)
- [ ] [QA] Write test plan for REQ-0002 (example directory completeness)
- [!] [QA] Manual browser validation of all slides (blocked — await Programmer)
- [!] [QA] Follow each examples/NN-*/README.md end-to-end (blocked — await Programmer)
- [!] [QA] Run `python scripts/validate_slides.py` and confirm exit 0 (blocked — await Programmer)

### Tech Lead
- [!] [Tech-Lead] Sprint 1 code review (blocked — triggers at sprint end, after QA sign-off)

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
