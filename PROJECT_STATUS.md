# PROJECT_STATUS.md — agentic-workflow-tutorial

**Last Updated**: 2026-04-16 (Sprint 7 opened — Presentation Overhaul begins)
**Current Sprint**: Sprint 7 — Markdown Pipeline + Content Restructure
**Sprint Goal**: Extract content to slides/*.md, rebuild with Forest Green design, restructure outline per REQ-0005, add stub stages for GitHub Stacks and Security

---

## Project Health

| Area | Status | Notes |
|------|--------|-------|
| Requirements | 🟢 Green | REQ-0001 through REQ-0004 all Implemented |
| Architecture | 🟢 Green | ARCH-001 Approved |
| Implementation | 🟢 Green | All content committed and TL-approved (Sprints 1–6) |
| Tests / Validation | 🟢 Green | validate_slides.py + CI + overflow checker (53/53) + accessibility audit |
| Documentation | 🟢 Green | README, all stage READMEs, speaker notes, diagrams, CLAUDE.md /plan process |
| CI / Deployment | 🟢 Green | GitHub Actions CI + GitHub Pages deploy workflow ready |

---

## Project Health

| Area | Status | Notes |
|------|--------|-------|
| Requirements | 🟢 Green | REQ-0001–REQ-0005 defined |
| Architecture | 🟡 Yellow | ARCH-002 needed for markdown pipeline |
| Implementation | 🟡 Yellow | Sprint 7 overhaul in progress |
| Tests / Validation | 🟢 Green | validate_slides.py + overflow checker in CI |
| Documentation | 🟢 Green | REQ-0005 fully specced |
| CI / Deployment | 🟢 Green | GitHub Actions CI + Pages ready |

---

## Sprint 7 — Markdown Pipeline + Content Restructure

**Sprint Goal**: Establish markdown-first content pipeline; restructure presentation outline per REQ-0005; apply Forest Green design; add stub stages for new content.

| Task | Owner | Status |
|------|-------|--------|
| ARCH-002: markdown pipeline architecture | Architect | Pending |
| Extract index.html → slides/NN-*.md | Programmer | Pending |
| Rebuild index.html (revealjs plugin, Forest Green) | Programmer | Pending |
| Expand Legacy Code Reality + add Scrum slide | Programmer | Pending |
| Move Five Stages + Prerequisites to Getting Started | Programmer | Pending |
| Add examples/05-stacks/ and examples/06-security/ stubs | Programmer | Pending |
| Rename examples/05-worktrees/ → examples/07-worktrees/ | Programmer | Pending |
| Update validate_slides.py | Programmer | Pending |
| Add placeholder slides for Stages 6 & 7 | Programmer | Pending |
| QA overflow + notes coverage check | QA Agent | Blocked |
| Sprint 7 code review | Tech Lead | Blocked |

**Future work (on-demand):**
- Full content for Stage 6 (GitHub Stacks) — Sprint 8
- Full content for Stage 7 (Security) — Sprint 9
- PDF export, Stage 3 diagram, color contrast audit

---

## Sprint History

### Sprint 6 — Slide Quality Fixes (2026-04-16)

**Verdict**: ✅ TL Approved — sprint closed

**Delivered**:
- `<thead>`/`<tbody>` added to all 5 affected tables (all 6 now consistent)
- `.two-col.compact` CSS modifier class added; inline `gap:1em` overrides eliminated
- "Gemini / Jules" product name update with improved speaker notes
- QA overflow audit: 53/53 slides pass at 1920×1080 (revealjs overflow checker)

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
