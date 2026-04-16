# QA Overflow & Best-Practices Audit Report — Sprint 6

**Date**: 2026-04-16
**Agent**: QA Agent
**Scope**: Content overflow audit and reveal.js best-practices review
**Presentation**: `index.html` (reveal.js 5.1.0, moon theme via CDN)
**Method**: Automated overflow checker (Puppeteer, 1920×1080 viewport) + full manual source review

---

## 1. Overflow Checker Output

```
Checking slides for overflow: /Users/aterrel/Dev/aterrel/agentic-tutorial/index.html

No overflow detected on any slides.

Total slides checked: 53
```

**Notes on checker execution:**
- Tool: `~/.claude/plugins/cache/revealjs-skill/revealjs/1.0.0/skills/revealjs/scripts/check-overflow.js`
- The checker requires `puppeteer` (not playwright). `npm install puppeteer` was needed before it would run.
- The checker accepts a file path, not a URL. Invoked with the absolute path to `index.html`.
- Slides are checked as `scrollHeight > clientHeight` or `scrollWidth > clientWidth` at 1920×1080 before reveal.js scaling is applied.

---

## 2. Overflow Findings

**No overflows detected by automated checker.**

All 53 slides pass at 1920×1080 native resolution.

Manual review of visually dense slides (see Section 4) confirms that font sizes are small enough to avoid overflow even in worst-case content slides. The reveal.js scale transform will further compress content at smaller viewports (1280×720 typical projector), but no slide content was identified as likely to break at presentation scale.

---

## 3. Slide Map (h/v Coordinates)

| h | v | Heading |
|---|---|---------|
| 0 | 0 | Agentic Workflow Tutorial (title) |
| 0 | 1 | The Five Stages |
| 0 | 2 | The Legacy Code Reality |
| 0 | 3 | What Is Claude Code? |
| 0 | 4 | Prerequisites |
| 1 | 0 | Prompting (Stage 1 intro) |
| 1 | 1 | What Is It? |
| 1 | 2 | Key Techniques |
| 1 | 3 | Permission Modes |
| 1 | 4 | Try It |
| 2 | 0 | Specification (Stage 2 intro) |
| 2 | 1 | The Problem With Pure Prompting |
| 2 | 2 | Two Key Documents |
| 2 | 3 | The Workflow |
| 2 | 4 | Try It |
| 3 | 0 | Single Agent (Stage 3 intro) |
| 3 | 1 | What Changes? |
| 3 | 2 | The Task Document Pattern |
| 3 | 3 | Try It |
| 4 | 0 | Multi-Agent Orchestration (Stage 4 intro) |
| 4 | 1 | Why Multiple Agents? |
| 4 | 2 | The Agent Tool |
| 4 | 3 | Agent Roles in This Tutorial |
| 4 | 4 | Try It |
| 5 | 0 | GitHub Worktrees (Stage 5 intro) |
| 5 | 1 | The Problem With Sequential Agents |
| 5 | 2 | How It Works |
| 5 | 3 | Architecture: Parallel Execution |
| 5 | 4 | Try It |
| 6 | 0 | What You've Learned |
| 6 | 1 | Next Steps |
| 6 | 2 | Resources |
| 7 | 0 | The Agentic Developer's Toolkit (Appendix A) |
| 7 | 1 | AI Models & Agents |
| 7 | 2 | Development Environment |
| 7 | 3 | Languages, Frameworks & Databases |
| 7 | 4 | Security & DevOps |
| 8 | 0 | Skills (Appendix B) |
| 8 | 1 | What Is a Skill? |
| 8 | 2 | Skill Anatomy |
| 8 | 3 | Skill Registries |
| 8 | 4 | This Tutorial Uses Skills |
| 9 | 0 | Harnesses (Appendix C) |
| 9 | 1 | What Is a Harness? |
| 9 | 2 | The agentic-project-starter Harness |
| 9 | 3 | Harness Components |
| 9 | 4 | When to Use a Harness |
| 10 | 0 | Model Context Protocol (MCP) (Appendix D) |
| 10 | 1 | What Is MCP? |
| 10 | 2 | MCP in Claude Code |
| 10 | 3 | MCP Server Categories |
| 10 | 4 | MCPs + Agents = Superpowers |
| 10 | 5 | Try It: Add a Browser MCP |

---

## 4. reveal.js Best-Practices Issues Found

### Issue 1: Five tables missing `<thead>` wrapper — MINOR

**Slides affected:**
- h=7,v=1 "AI Models & Agents"
- h=7,v=2 "Development Environment"
- h=7,v=4 "Security & DevOps"
- h=9,v=3 "Harness Components"
- h=10,v=3 "MCP Server Categories"

**Description:** Five of the six `.tool-table` tables use `<tr><th>...</th></tr>` directly inside `<table>` without a `<thead>` wrapper. Only the Permission Modes table (h=1,v=3) uses `<thead>`. Without `<thead>`, some screen readers may not identify header rows correctly, and CSS rules targeting `thead th` will not apply if added in future.

**Current pattern (5 tables):**
```html
<table class="tool-table">
  <tr><th>Tool</th><th>Role</th></tr>
  <tr><td>...</td><td>...</td></tr>
```

**Recommended pattern:**
```html
<table class="tool-table">
  <thead>
    <tr><th>Tool</th><th>Role</th></tr>
  </thead>
  <tbody>
    <tr><td>...</td><td>...</td></tr>
  </tbody>
```

**Severity:** Minor — no visual or overflow impact, but inconsistent with HTML best practice and the one table that does use `<thead>`.

---

### Issue 2: Visually dense slides — content density advisory

**Slides flagged for high list-item count (not overflow, but presentation risk):**

| Slide | h/v | Li count | Issue |
|-------|-----|----------|-------|
| "What Is Claude Code?" | h=0,v=3 | 12 (in two-col) | 12 bullet points across two panels; very small font (0.72em on body text) |
| "Skill Anatomy" | h=8,v=2 | 15 (in two-col) | 15 items across two panels with two h4 subheadings; densest slide in deck |
| "When to Use a Harness" | h=9,v=4 | 9 (in two-col) | Two h4 headings + 9 bullets; adequate spacing, borderline |
| "What Is a Harness?" | h=9,v=1 | 10 (in two-col) | Two h4 headings + 10 bullets; borderline |
| "Two Key Documents" | h=2,v=2 | 8 (in two-col) | Includes h4 headings + italic footnotes |
| "Languages, Frameworks & Databases" | h=7,v=3 | 8 (in two-col) | Two h4 headings + 8 bullets |

**Most critical:** h=8,v=2 "Skill Anatomy" with 15 list items (7 in left column, 4+4 in right with two h4 sub-sections). At a projector resolution of 1280×720, the scaled font size will be approximately 0.82em × 0.72em ≈ 0.59em effective — potentially below comfortable reading distance at the back of a room.

**Severity:** Low for automated overflow (none detected), Moderate for live presentation readability at small venues.

---

### Issue 3: Inline `style` overrides on `.two-col` — MINOR

**Slides affected:**
- h=0,v=2 "The Legacy Code Reality": `<div class="two-col" style="gap:1em;">`
- h=0,v=3 "What Is Claude Code?": `<div class="two-col" style="gap:1em;">`
- Five other slides use `<div class="two-col">` without override

**Description:** Two slides override the `gap` defined in `custom.css` (gap: 2em) via inline style (gap: 1em). This is inconsistent — if the default gap needs changing, it should be in `custom.css`, not per-slide inline styles. The `custom.css` gap of `2em` may be intentionally overridden to squeeze content, which is a symptom of those slides being on the edge of density.

**Severity:** Minor — cosmetic inconsistency; no functional impact.

---

### Issue 4: Section 0 uses `h2` for all non-title slides — ACCEPTABLE

**Description:** The CLAUDE.md architecture note specifies "h1 for title, h2 for section/major, h3 for stage sub-slides." The title slide (h=0,v=0) correctly uses `h1`. The four other Section 0 slides (Five Stages, Legacy Code Reality, What Is Claude Code?, Prerequisites) all use `h2`. These are conceptually overview/orientation slides for the whole tutorial, so `h2` is the correct choice. However, they sit structurally at the same vertical level as the Stage intro slides (Prompting, Specification, etc.) which also use `h2`.

**Finding:** No issue — heading hierarchy is correct. The accessibility audit (Sprint 4) already verified 51/51 headings as consistent. Post Sprint 5 additions (two new slides) maintain the same pattern: h=0,v=3 "What Is Claude Code?" uses `h2` and h=1,v=3 "Permission Modes" uses `h3`. Both are correct per the heading convention.

---

### Issue 5: Speaker notes coverage — PASS

All 53 slides have `<aside class="notes">` elements. This matches the Sprint 4 accessibility audit finding of 100% coverage.

No notes are empty (all contain substantive text). The previous concern about the Resources slide (h=6,v=2) was checked: it has notes with 3 sentences — brief but adequate for a closing slide.

---

### Issue 6: `max-height: 380px` on code blocks — INFORMATIONAL

**Location:** `assets/css/custom.css` line 150: `.reveal pre code { max-height: 380px; }`

**Description:** Code blocks are capped at 380px height. At 1920×1080, this is about 35% of the slide height — appropriate. However, the "The Task Document Pattern" slide (h=3,v=2) contains a 17-line Markdown code block with generous line-height. At small viewports, the code block scroll truncation may be visible. The automated checker did not flag overflow here because `scrollHeight > clientHeight` checks the slide container, not inner elements with `overflow: auto`.

**Severity:** Informational — not a bug, but presenters should be aware the code block is scrollable at small viewports.

---

### Issue 7: "dontAsk" mode listed in todo.md but not in slide — RESOLVED

The `agents/todo.md` Sprint 5 task listed "dontAsk" as one of the 6 permission modes to add. The implemented slide (h=1,v=3 "Permission Modes") uses "bypassPermissions" instead. This is the correct Claude Code flag name (`--bypassPermissions`); "dontAsk" does not exist as a real mode. The implementation is correct.

---

### Issue 8: `Gemini / Antigravity` product name may be outdated — INFORMATIONAL

**Slide:** h=7,v=1 "AI Models & Agents" — the table entry reads "Gemini / Antigravity" with the description "Google's multimodal and agentic coding alternatives."

"Antigravity" appears to be a reference to an internal Google project name that may not be a current public product. Presenters should verify this is still the correct name before delivery.

**Severity:** Informational — no structural or overflow impact.

---

## 5. Summary of Findings

| # | Issue | Severity | Slides Affected | Fix Needed? |
|---|-------|----------|-----------------|-------------|
| 1 | 5 tables missing `<thead>` | Minor | h=7v1, h=7v2, h=7v4, h=9v3, h=10v3 | Optional |
| 2 | High list-item density (no overflow, presentation risk) | Low/Moderate | h=8v2 most critical; 5 others | Optional |
| 3 | Inline `style` gap overrides on `.two-col` | Minor | h=0v2, h=0v3 | Optional |
| 4 | Heading hierarchy in Section 0 | None | — | No fix needed |
| 5 | Speaker notes coverage | None (PASS) | — | No fix needed |
| 6 | `max-height: 380px` code block scroll | Informational | h=3v2 | No fix needed |
| 7 | "dontAsk" vs "bypassPermissions" | None (resolved) | — | No fix needed |
| 8 | "Gemini / Antigravity" product name | Informational | h=7v1 | Verify before delivery |

---

## 6. Overall Verdict

**PASS**

The automated overflow checker found no overflow on any of the 53 slides at 1920×1080. No issues block delivery of the presentation. All slides have speaker notes. The heading hierarchy is consistent and follows the project convention.

The most actionable finding is the missing `<thead>` on 5 of 6 tables (Issue 1 — minor inconsistency with the one table that does use it). The "Skill Anatomy" slide (Issue 2) is the densest slide in the deck and may benefit from splitting into two slides if the tutorial is ever adapted for smaller venues.

---

## 7. Recommended Fixes (Priority Order)

### Fix A — Add `<thead>`/`<tbody>` to 5 tables (Minor, low effort)

For each of the 5 affected tables (h=7v1, h=7v2, h=7v4, h=9v3, h=10v3), wrap the header row in `<thead>` and the data rows in `<tbody>`:

```html
<!-- Before -->
<table class="tool-table">
  <tr><th>Tool</th><th>Role</th></tr>
  <tr><td>...</td><td>...</td></tr>
</table>

<!-- After -->
<table class="tool-table">
  <thead>
    <tr><th>Tool</th><th>Role</th></tr>
  </thead>
  <tbody>
    <tr><td>...</td><td>...</td></tr>
  </tbody>
</table>
```

### Fix B — "Skill Anatomy" slide: split or reduce (Low/Moderate, medium effort)

Slide h=8,v=2 "Skill Anatomy" has 15 list items. Options:
1. Split into two slides: "Frontmatter Controls" and "Where Skills Live / Bundled Skills"
2. Remove 2–3 less essential items from the Frontmatter list (e.g., `user-invocable: false` and `model`/`effort` could move to speaker notes only)

### Fix C — Move inline gap overrides to CSS (Minor, low effort)

In `assets/css/custom.css`, add a modifier class:

```css
.two-col.compact {
  gap: 1em;
}
```

Then in `index.html`, change:
```html
<div class="two-col" style="gap:1em;">
```
to:
```html
<div class="two-col compact">
```

Applies to h=0,v=2 and h=0,v=3.

### Fix D — Verify "Gemini / Antigravity" product name (Informational)

Before next delivery, confirm whether "Antigravity" is still the correct public name for Google's agentic coding tool, or replace with the current product name (e.g., "Gemini Code Assist" or similar).

---

*QA Agent — Sprint 6 — 2026-04-16*

---

## Sprint 6 Post-Fix Verification (commit 6bedaf6)

**Date**: 2026-04-16

### Overflow check result

```
Checking slides for overflow: /Users/aterrel/Dev/aterrel/agentic-tutorial/index.html

No overflow detected on any slides.

Total slides checked: 53
```

### Fix verification

| Fix | Expected | Actual | Pass? |
|-----|----------|--------|-------|
| Fix A: `<thead>` count | 6 | 6 | ✅ |
| Fix C: inline `gap:1em` | 0 | 0 | ✅ |
| Fix C: `.two-col.compact` in CSS | present | present | ✅ |
| Fix D: "Jules" in h=7v1 | present | present | ✅ |

**Verdict**: PASS
