# agents/todo.md — agentic-workflow-tutorial Task Tracker

## Sprint 7 — Markdown Pipeline + Content Restructure (2026-04-16 → )

### Software Architect
- [ ] [Arch] ARCH-002: Markdown-first slide pipeline architecture (new `slides/` structure, index.html generation, new examples/ layout)

### Programmer
- [ ] [Prog] Extract all current index.html content into `slides/NN-name.md` files per REQ-0005 outline
- [ ] [Prog] Rebuild index.html using revealjs plugin scaffold (Forest Green palette, pt font sizes)
- [ ] [Prog] Expand "The Legacy Code Reality" slide content
- [ ] [Prog] Add "How Teams Solve It Today" (scrum process) slide to Section 0
- [ ] [Prog] Move "The Five Stages" and "Prerequisites" to new Getting Started section
- [ ] [Prog] Add `examples/05-stacks/` stub (README.md) for GitHub Stacks stage
- [ ] [Prog] Add `examples/06-security/` stub (README.md) for Security stage
- [ ] [Prog] Rename `examples/05-worktrees/` → `examples/07-worktrees/`
- [ ] [Prog] Update `scripts/validate_slides.py` for new examples/ structure
- [ ] [Prog] Add placeholder slides for Stage 6 (GitHub Stacks) and Stage 7 (Security) — full content in Sprint 8/9

### QA Agent
- [ ] [QA] Run overflow check after Programmer completes pipeline rebuild
- [ ] [QA] Verify all 100% speaker note coverage maintained
- [ ] [QA] Verify validate_slides.py exits 0

### Tech Lead
- [!] [Tech-Lead] Sprint 7 code review (blocked — triggers at sprint end)

---

## Completed — Sprint 6 (2026-04-16)

### Programmer
- [x] [Prog] Add `<thead>`/`<tbody>` to 5 tables missing them (h=7v1, h=7v2, h=7v4, h=9v3, h=10v3) — all 6 tables now have correct semantic markup
- [x] [Prog] Move inline `style="gap:1em"` overrides on two-col slides (h=0v2, h=0v3) to `.two-col.compact` CSS class in custom.css
- [x] [Prog] Update "Gemini / Antigravity" → "Gemini / Jules" on h=7v1; update speaker notes to reference Jules

### QA Agent
- [x] [QA] Run overflow check after Programmer fixes — PASS, 53/53 slides

### Tech Lead
- [x] [Tech-Lead] Sprint 6 code review — Approved (2026-04-16)

---

## Future Work (no active sprint)
- [ ] [Prog] Optional: export presentation to PDF via reveal.js print mode
- [ ] [Prog] Optional: add Stage 3 single-agent architecture diagram
- [ ] [QA] Formal color contrast audit with axe-core
- [ ] [Prog] Optional: expand appendix speaker notes with discussion questions
- [ ] [Prog] Optional: split "Skill Anatomy" slide (h=8,v=2) into two slides — 15 list items is the densest slide, may be hard to read at small venues — ref QA-overflow-sprint6-2026-04-16.md Fix B

---

## Completed — Sprint 5 (2026-04-16)

### Claude Manager
- [x] [Claude-Mgr] Process: run /plan before /go at each session start — adopted this session

### Programmer
- [x] [Prog] Fix slide 0/2 ("The Legacy Code Reality") — overflow fixed, font sizes reduced
- [x] [Prog] Add "What Is Claude Code?" orientation slide at h=0 v=3
- [x] [Prog] Add prompt modes slide in Stage 1 after "Key Techniques"
- [x] [Prog] Update CLAUDE.md dev workflow section to document /plan-before-/go process

### Tech Lead
- [x] [Tech-Lead] Sprint 5 code review — Approved (2026-04-16)

---

## Completed — Sprint 4 (2026-04-16)

### Programmer
- [x] [Prog] Optional: publish to GitHub Pages

### QA Agent
- [x] [QA] Accessibility audit (keyboard navigation, color contrast)

### Product Manager
- [x] [Prod-Mgr] REQ-0004: Speaker notes quality expansion

### Tech Lead
- [x] [Tech-Lead] Sprint 4 code review — Approved (2026-04-16)

---

## Completed — Sprint 3 (2026-04-16)

### Programmer
- [x] [Prog] Add intro slide on key points from Michael Feathers' "Working Effectively with Legacy Code"
- [x] [Prog] Add GitHub Actions CI for validate_slides.py (S2-05)
- [x] [Prog] Add `assets/img/` diagrams for multi-agent and worktree stages

### Tech Lead
- [x] [Tech-Lead] Sprint 3 code review — Approved (2026-04-16)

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
