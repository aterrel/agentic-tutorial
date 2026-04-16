# PROJECT_STATUS.md — agentic-workflow-tutorial

**Last Updated**: 2026-04-16 (Sprint 6 opened — Slide Quality Fixes)
**Current Sprint**: Sprint 6 — Slide Quality Fixes
**Sprint Goal**: Fix HTML table semantics, extract CSS modifier class, verify product name accuracy

---

## Project Health

| Area | Status | Notes |
|------|--------|-------|
| Requirements | 🟢 Green | REQ-0001 through REQ-0004 all Implemented |
| Architecture | 🟢 Green | ARCH-001 Approved |
| Implementation | 🟡 Yellow | Sprint 6 P0 fixes pending (table semantics, CSS class, product name) |
| Tests / Validation | 🟢 Green | validate_slides.py + CI + Playwright browser validation + accessibility audit |
| Documentation | 🟢 Green | README, all stage READMEs, speaker notes, diagrams, CLAUDE.md /plan process |
| CI / Deployment | 🟢 Green | GitHub Actions CI + GitHub Pages deploy workflow ready |

---

## Sprint 6 — Slide Quality Fixes

**Status**: 🟡 In Progress

**Sprint Goal**: Address P0 findings from QA overflow audit: fix HTML table semantics, extract CSS modifier class, verify product name accuracy.

**Sprint Backlog:**

| Task | Owner | Priority | Status |
|------|-------|----------|--------|
| Add `<thead>`/`<tbody>` to 5 tables (h=7v1, h=7v2, h=7v4, h=9v3, h=10v3) | Programmer | P0 | Pending |
| Move inline `gap:1em` overrides to `.two-col.compact` CSS class (h=0v2, h=0v3) | Programmer | P0 | Pending |
| Verify / update "Gemini / Antigravity" product name on h=7v1 | Programmer | P0 | Pending |
| Run overflow check after Programmer fixes | QA Agent | P0 | Blocked |
| Sprint 6 code review | Tech Lead | P0 | Blocked (triggers at sprint end) |

**Future work (on-demand):**
- Add PDF export documentation (manual process via `?print-pdf`)
- Add additional stage diagrams (Stage 3 single-agent)
- Expand appendix speaker notes with discussion questions
- Formal color contrast measurement with axe-core
- Optional: split "Skill Anatomy" slide into two slides (ref QA Fix B)

---

## Sprint History

### Sprint 5 — Content Fixes + Orientation Slides (2026-04-16)

**Verdict**: ✅ TL Approved — sprint closed

**Delivered**:
- Slide 0/2 overflow fix: proportional font-size reduction (0.75→0.68em) + tighter spacing
- "What Is Claude Code?" orientation slide at h=0 v=3: model layer, tool categories, extensibility
- "Permission Modes" slide in Stage 1: table of 6 modes (Default, Plan, acceptEdits, Auto, bypassPermissions, Headless)
- CLAUDE.md: /plan-before-/go session workflow documented
- Process change: /plan now required before /go at each session start

### Sprint 4 — Publishing + Quality (2026-04-16)


**Verdict**: ✅ TL Approved — sprint closed (third consecutive clean approval)

**Delivered**:
- REQ-0004: speaker notes quality spec
- index.html: 13 discussion questions, 6 Try It example prompts, 5 presenter cues
- Accessibility: `role="img"` on SVGs, `aria-label` on `.reveal`
- `.github/workflows/deploy.yml`: GitHub Pages deployment (validate-then-deploy)
- QA accessibility audit report

### Sprint 3 — CI + Content + Diagrams (2026-04-16)

**Verdict**: ✅ TL Approved — sprint closed

**Delivered**:
- "The Legacy Code Reality" intro slide (Feathers, slide 3/51)
- `.github/workflows/validate.yml`: GitHub Actions CI
- `assets/img/multi-agent-architecture.svg` + `assets/img/worktree-parallel.svg`
- Stage 4 and Stage 5 slides updated to use SVG diagrams

### Sprint 2 — Polish + Browser Validation (2026-04-15 → 2026-04-16)

**Verdict**: ✅ TL Approved — sprint closed

**Delivered**:
- README.md tutorial-specific content
- Stage 3 pytest working-directory note
- REQ-0003: formal AC for Appendix A–D
- Browser validation: 51/51 slides, all ACs verified via Playwright

### Sprint 1 — Core Presentation + Example Directories (2026-04-15)

**Verdict**: ✅ TL Conditional Approval — sprint closed

**Delivered**:
- index.html: 51-slide reveal.js tutorial (5 stages + appendix A–D)
- examples/01–05: all tutorial stage directories
- scripts/validate_slides.py, assets/css/custom.css, README.md
- REQ-0001, REQ-0002, ARCH-001

---

## Key File Locations

| Artifact | Path |
|----------|------|
| Project objectives | `PROJECT.md` |
| Project config | `CLAUDE.md` |
| Sprint status | `PROJECT_STATUS.md` |
| Task tracker | `agents/todo.md` |
| Requirements | `agents/requirements/REQ-0001.md` through `REQ-0004.md` |
| Architecture | `agents/architecture/ARCH-001.md` |
| TL reviews | `agents/reviews/code/TL-review-sprint[1-4]-*.md` |
| QA reports | `agents/reviews/QA-*.md` |
| CI workflows | `.github/workflows/validate.yml`, `.github/workflows/deploy.yml` |
| Diagrams | `assets/img/multi-agent-architecture.svg`, `assets/img/worktree-parallel.svg` |
| Agent workflow | `agents/workflow/agents.md` |
