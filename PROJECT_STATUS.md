# PROJECT_STATUS.md — agentic-workflow-tutorial

**Last Updated**: 2026-04-16 (Sprint 5 opened — content fixes + orientation slides)
**Current Sprint**: Sprint 5
**Sprint Goal**: Fix slide 0/2 overflow; add "What Is Claude Code?" orientation slide; add prompt modes slide in Stage 1; document /plan-before-/go workflow

---

## Project Health

| Area | Status | Notes |
|------|--------|-------|
| Requirements | 🟢 Green | REQ-0001 through REQ-0004 all Implemented |
| Architecture | 🟢 Green | ARCH-001 Approved |
| Implementation | 🟡 Yellow | Sprint 5 content tasks in progress |
| Tests / Validation | 🟢 Green | validate_slides.py + CI + Playwright browser validation + accessibility audit |
| Documentation | 🟢 Green | README, all stage READMEs, speaker notes, diagrams |
| CI / Deployment | 🟢 Green | GitHub Actions CI + GitHub Pages deploy workflow ready |

---

## Sprint 5 — Content Fixes + Orientation Slides (2026-04-16 → )

**Sprint Goal**: Fix existing overflow bug; add missing orientation content (what Claude Code is, permission modes)

### Sprint Backlog — Pending

| Task | Owner | Status |
|------|-------|--------|
| Fix slide 0/2 overflow ("The Legacy Code Reality") | Programmer | Pending |
| Add "What Is Claude Code?" slide at h=0 v=3 | Programmer | Pending |
| Add prompt modes slide in Stage 1 after "Key Techniques" | Programmer | Pending |
| Update CLAUDE.md dev workflow (/plan before /go) | Programmer | Pending |
| Sprint 5 code review | Tech Lead | Blocked (awaiting Programmer) |

### Process Change (Sprint 5)
- /plan is now run before /go at each session start (adopted Sprint 5)

---

---

## Sprint History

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
