# ARCH-002: Markdown-First Slide Pipeline

**Status**: Approved
**Created**: 2026-04-16
**Author**: Software Architect
**REQ Reference**: REQ-0005
**Approved By**: Tech Lead

---

## Overview

This document defines the architecture for the complete overhaul described in REQ-0005.
The current `index.html` monolith (1,400 lines) is replaced by a markdown-first authoring
pipeline: all slide content is written as `slides/NN-name.md` files, and `index.html`
becomes a thin scaffold that loads them via reveal.js `data-markdown`. Simultaneously, the
visual design is migrated from the moon theme to a Forest Green dark palette, inline `em`
font sizing is migrated to `pt`, and the examples directory is restructured to match the
new seven-stage content outline.

This document supersedes the "slides as HTML fragments" intent of ARCH-001 §Key Design
Decisions item 2 and replaces it with the markdown-first approach.

---

## Context

ARCH-001 described slides as `slides/NN-*.html` fragments. In practice, the Programmer
wrote all slide content directly into a monolithic `index.html` instead. The result is a
1,400-line file where every content edit risks breaking unrelated slides. The overflow
issues patched across Sprints 2–6 are symptoms of this root cause.

REQ-0005 mandates:
- Markdown-first authoring (`slides/NN-name.md`, one file per section)
- Forest Green dark palette replacing the moon theme
- Two new stages (GitHub Stacks, Security) and demotion of Worktrees to Appendix E
- `validate_slides.py` updated to reflect the new `examples/` structure

The reveal.js markdown plugin supports external `.md` files via `data-markdown` on
`<section>` elements. This is the mechanism used. It requires an HTTP server (file://
blocks cross-origin fetch) — the project already documents `python -m http.server 8080`
as the standard dev command, so no new tooling is introduced.

---

## Design

### Content Pipeline (ASCII Diagram)

```
  Author edits                reveal.js runtime            Learner browser
  ──────────────              ───────────────────────       ────────────────
  slides/
  ├── 00-why-this-exists.md ─┐
  ├── 01-getting-started.md  │  <section data-markdown="slides/NN-name.md">
  ├── 02-prompting.md        │  reveal.js fetches each .md file over HTTP,
  ├── 03-specification.md    ├─ parses --- / -- separators into <section>
  ├── 04-single-agent.md     │  elements, renders Markdown → HTML, applies
  ├── 05-multi-agent.md      │  syntax highlighting via RevealHighlight.
  ├── 06-github-stacks.md    │
  ├── 07-security.md         │              ↓
  ├── 08-conclusion.md       │
  ├── 09-appendix-a-tools.md │        index.html
  ├── 10-appendix-b-skills.md│  (thin scaffold — no inline slide content)
  ├── 11-appendix-c-harnesses│        ↓
  ├── 12-appendix-d-mcps.md  │  python -m http.server 8080
  └── 13-appendix-e-worktrees┘        ↓
                                 Browser → http://localhost:8080
                                 Learner navigates with arrow keys

  assets/css/custom.css      ──→  Forest Green overrides loaded by index.html
  (no moon.css; black.css base)
```

### Module Structure

```
agentic-workflow-tutorial/
├── index.html                         # Thin scaffold; one <section data-markdown> per slide file
├── slides/
│   ├── 00-why-this-exists.md          # Section 0: Title, What Is CC?, Legacy Code, Scrum
│   ├── 01-getting-started.md          # Section 1: Five Stages, Prerequisites
│   ├── 02-prompting.md                # Stage 2: Prompting
│   ├── 03-specification.md            # Stage 3: Specification
│   ├── 04-single-agent.md             # Stage 4: Single Agent
│   ├── 05-multi-agent.md              # Stage 5: Multi-Agent
│   ├── 06-github-stacks.md            # Stage 6: GitHub Stacked PRs (NEW)
│   ├── 07-security.md                 # Stage 7: Security (NEW)
│   ├── 08-conclusion.md               # Conclusion + Resources
│   ├── 09-appendix-a-tools.md         # Appendix A: Tools
│   ├── 10-appendix-b-skills.md        # Appendix B: Skills
│   ├── 11-appendix-c-harnesses.md     # Appendix C: Harnesses
│   ├── 12-appendix-d-mcps.md          # Appendix D: MCPs
│   └── 13-appendix-e-worktrees.md     # Appendix E: Worktrees (demoted from Stage 5)
├── examples/
│   ├── 01-prompting/                  # existing (no content changes in Sprint 7)
│   ├── 02-specification/              # existing
│   ├── 03-single-agent/               # existing
│   ├── 04-multi-agent/                # existing
│   ├── 05-stacks/                     # NEW — GitHub stacked PRs hands-on
│   │   └── README.md
│   ├── 06-security/                   # NEW — security practices hands-on
│   │   └── README.md
│   └── 07-worktrees/                  # RENAMED from 05-worktrees/
│       ├── README.md
│       └── setup.sh
├── assets/
│   ├── css/custom.css                 # Replaced with Forest Green palette
│   └── img/                           # Existing SVG diagrams (palette update needed)
└── scripts/
    └── validate_slides.py             # Updated for new examples/ structure
```

### Key Interfaces

#### 1. `index.html` — Full Skeleton

The rebuilt `index.html` contains no inline slide content. Every `<section>` element
carries a `data-markdown` attribute pointing to a file in `slides/`. The markdown plugin
is added to `Reveal.initialize`.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Agentic Workflow Tutorial</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0,
        maximum-scale=1.0, user-scalable=no">

  <!-- reveal.js core — pinned to 5.1.0 via jsDelivr CDN -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reset.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.css">
  <!-- Base theme: black.css (dark base; moon.css is REMOVED) -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/theme/black.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/highlight/monokai.css">
  <!-- Google Font: JetBrains Mono — monospace-adjacent terminal aesthetic -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="stylesheet"
        href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap">
  <!-- Forest Green palette + component overrides (replaces moon color variables) -->
  <link rel="stylesheet" href="assets/css/custom.css">
</head>
<body>
<div class="reveal" aria-label="Agentic Workflow Tutorial presentation">
<div class="slides">

  <section data-markdown="slides/00-why-this-exists.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/01-getting-started.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/02-prompting.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/03-specification.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/04-single-agent.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/05-multi-agent.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/06-github-stacks.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/07-security.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/08-conclusion.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/09-appendix-a-tools.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/10-appendix-b-skills.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/11-appendix-c-harnesses.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/12-appendix-d-mcps.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

  <section data-markdown="slides/13-appendix-e-worktrees.md"
           data-separator="^\n---\n"
           data-separator-vertical="^\n--\n"
           data-separator-notes="^Notes:"></section>

</div><!-- .slides -->
</div><!-- .reveal -->

<script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.js"></script>
<script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/notes/notes.js"></script>
<script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/highlight/highlight.js"></script>
<script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/markdown/markdown.js"></script>
<script>
  Reveal.initialize({
    hash: true,
    slideNumber: 'c/t',
    overview: true,
    transition: 'slide',
    transitionSpeed: 'fast',
    plugins: [ RevealMarkdown, RevealNotes, RevealHighlight ]
  });
</script>
</body>
</html>
```

#### 2. Slide Separator Convention

Every `.md` file uses the same separator pattern (configured once in `index.html`):

| Separator | Markdown | Effect |
|-----------|----------|--------|
| Horizontal (new top-level section) | blank line + `---` + blank line | New `<section>` column in reveal.js nav |
| Vertical (sub-slide within section) | blank line + `--` + blank line | New `<section>` row in reveal.js nav |
| Speaker notes | `Notes:` on its own line | Text below goes into `<aside class="notes">` |

Example `.md` structure:

```markdown
## Stage Title
Stage badge intro slide content here.

Notes:
Speaker notes for this slide go here.

--

## What Is It?
Body content for sub-slide.

Notes:
Speaker notes for sub-slide.

---

## Next Top-Level Section
...
```

**Important**: The `data-separator` regex is `^\n---\n` (requires surrounding blank lines),
so a Markdown horizontal rule (`---`) without blank lines will NOT split slides — authors
can safely use `---` inside code fences or tables without triggering a slide break.

#### 3. HTML-in-Markdown Strategy

Reveal.js passes `.md` files through its Markdown plugin, which preserves raw HTML blocks.
The decision is: **allow raw HTML blocks inside `.md` files** for components that require
custom CSS classes (`.tool-table`, `.two-col`, `.callout`, `.stage-badge`).

This is preferable to a preprocessor because it requires no build step. The rule of thumb:
- Pure text, headings, lists, code fences → write as Markdown
- Layouts requiring CSS classes (two-column, callout, tool table) → write as raw HTML block

Example inside a `.md` file:

```html
<div class="two-col">
<div>

**Left column** — written with Markdown inside the HTML block.

</div>
<div>

**Right column** — reveal.js renders Markdown inside raw HTML nodes.

</div>
</div>
```

Authors should keep HTML blocks as small as possible — wrap only the structural container,
keep leaf content in Markdown.

#### 4. Forest Green Palette — `assets/css/custom.css` Changes

The entire `custom.css` file is rewritten to:
1. Override reveal.js theme CSS variables with Forest Green palette values
2. Migrate all component font sizes from `em` to `pt`
3. Replace the blue/teal (`#7ec8e3`) accent with green (`#4E9F3D`)

**CSS variable overrides to add at the top of `custom.css`:**

```css
/* ── Forest Green palette — overrides black.css theme variables ── */
:root {
  --r-background-color: #191A19;
  --r-main-color: #E8E8E8;
  --r-heading-color: #4E9F3D;
  --r-link-color: #4E9F3D;
  --r-link-color-hover: #6dc45a;
  --r-selection-background-color: #1E5128;
  --r-selection-color: #FFFFFF;
  --r-main-font: 'JetBrains Mono', 'Courier New', monospace;
  --r-heading-font: 'JetBrains Mono', 'Courier New', monospace;
  --r-code-font: 'JetBrains Mono', 'Courier New', monospace;
}

/* Force background on .reveal wrapper (some themes set it on <body>) */
.reveal-viewport {
  background: #191A19;
}
```

**Component-level changes (migrate em → pt, replace #7ec8e3 → #4E9F3D):**

| Component | Old accent | New accent | Font size unit |
|-----------|-----------|-----------|---------------|
| `.stage-badge` | `#2a6596` bg | `#1E5128` bg, `#4E9F3D` border | `em` → `pt` |
| `.callout` | `#7ec8e3` border | `#4E9F3D` border | `em` → `pt` |
| `.tool-table th` | `#7ec8e3` color | `#4E9F3D` color | `em` → `pt` |
| `.agent-card` | `#7ec8e3` tint | `#4E9F3D` tint | `em` → `pt` |
| `.reveal h3` | `#7ec8e3` | `#4E9F3D` | `em` → `pt` |
| `.reveal h4` | `#a8d8ea` | `#6dc45a` | `em` → `pt` |
| `.byline a` | `#7ec8e3` | `#4E9F3D` | — |
| `.muted` (new) | — | `#8A8A8A` | — |

All `rgba(126, 200, 227, …)` tints are replaced with `rgba(78, 159, 61, …)` (the accent
green) at the same opacity values.

**Font sizing convention for new slides:**
Every font-size in `.md` files and `custom.css` must use `pt`, not `em`. The revealjs
plugin scales `pt` correctly relative to the viewport; `em` compounds with the parent
element and causes unpredictable overflow. During the rebuild all existing inline `em`
styles are migrated to approximate `pt` equivalents (reference: `0.72em` code ≈ `11pt`,
`0.85em` callout ≈ `13pt`, `0.65em` badge ≈ `10pt`).

#### 5. `validate_slides.py` — Updated Interface

```python
REQUIRED_FILES = [
    "index.html",
    "assets/css/custom.css",
    # Slide markdown files
    "slides/00-why-this-exists.md",
    "slides/01-getting-started.md",
    "slides/02-prompting.md",
    "slides/03-specification.md",
    "slides/04-single-agent.md",
    "slides/05-multi-agent.md",
    "slides/06-github-stacks.md",
    "slides/07-security.md",
    "slides/08-conclusion.md",
    "slides/09-appendix-a-tools.md",
    "slides/10-appendix-b-skills.md",
    "slides/11-appendix-c-harnesses.md",
    "slides/12-appendix-d-mcps.md",
    "slides/13-appendix-e-worktrees.md",
    # Example directories — required files
    "examples/01-prompting/README.md",
    "examples/01-prompting/prompts/01-basic-ask.md",
    "examples/01-prompting/prompts/02-iterate.md",
    "examples/02-specification/README.md",
    "examples/02-specification/PROJECT.md.starter",
    "examples/02-specification/CLAUDE.md.starter",
    "examples/03-single-agent/README.md",
    "examples/03-single-agent/task.md",
    "examples/03-single-agent/starter-code/checklist_parser.py",
    "examples/03-single-agent/starter-code/test_checklist.py",
    "examples/04-multi-agent/README.md",
    "examples/04-multi-agent/CLAUDE.md",
    "examples/05-stacks/README.md",       # NEW
    "examples/06-security/README.md",     # NEW
    "examples/07-worktrees/README.md",    # RENAMED from 05-worktrees
    "examples/07-worktrees/setup.sh",     # RENAMED from 05-worktrees
]

REQUIRED_DIRS = [
    "examples/01-prompting",
    "examples/02-specification",
    "examples/03-single-agent",
    "examples/04-multi-agent",
    "examples/05-stacks",         # NEW
    "examples/06-security",       # NEW
    "examples/07-worktrees",      # RENAMED
]
```

### Data Flow

```
Author writes slides/NN-name.md
  → git commit
  → python -m http.server 8080  (must be HTTP, not file://)
  → Browser GETs http://localhost:8080/index.html
  → Browser GETs reveal.js, black.css, markdown plugin from CDN
  → Browser GETs assets/css/custom.css  (Forest Green overrides)
  → Browser GETs slides/NN-name.md for each <section data-markdown>
  → RevealMarkdown splits .md on --- / -- separators → <section> tree
  → RevealHighlight applies monokai syntax highlighting to code fences
  → RevealNotes registers speaker notes from "Notes:" blocks
  → Learner navigates with arrow keys; vertical sections navigable with down arrow
  → "Try It" slide links to examples/NN-*/  (opened in terminal by learner)
```

---

## Key Design Decisions

| Decision | Options Considered | Chosen | Rationale |
|----------|--------------------|--------|-----------|
| Slide authoring format | HTML fragments (ARCH-001), Markdown files, JSX/MDX | Markdown files (`slides/NN-name.md`) | Content-first; each section independently editable; no build step needed |
| Markdown loading mechanism | reveal.js `data-markdown` (CDN plugin), custom preprocessor, Pandoc build step | `data-markdown` with CDN plugin | Zero build pipeline; already supported by reveal.js 5.x CDN |
| Base theme | moon.css (current), black.css, custom theme from scratch | `black.css` + custom overrides | black.css provides the dark base closest to Forest Green; fewer override variables than starting from moon.css |
| Font | System sans (current implied by moon), Google Font monospace | JetBrains Mono via Google Fonts | Terminal aesthetic matches the tutorial subject; free, widely supported, single CDN request |
| Font size units | `em` (current), `pt`, `rem`, `vw` | `pt` | RevealJS plugin scales `pt` correctly relative to viewport; `em` compounds unpredictably |
| HTML-in-Markdown strategy | Disallow HTML (pure Markdown), allow HTML blocks, separate component files | Allow raw HTML blocks | Avoids build step; reveal.js already supports it; keeps complex layouts in the files that need them |
| Examples directory rename | Keep `05-worktrees/`, renumber new dirs | Renumber: `05-stacks/`, `06-security/`, `07-worktrees/` | Preserves semantic ordering (worktrees is now appendix-level); ordering in `ls` output matches slide deck order |
| Speaker notes delimiter | `Note:`, `Notes:`, `<!-- .element -->` | `Notes:` (configured in `data-separator-notes`) | Standard reveal.js markdown plugin convention; unambiguous |

---

## Consequences

### Positive
- Individual slide files are short and independently editable — parallel agent work is trivial
- No build pipeline: the only dev command is `python -m http.server 8080`
- Content is in Markdown — non-technical contributors can edit slides without knowing HTML
- Forest Green palette eliminates low-contrast issues reported in learner feedback
- Font size migration to `pt` resolves the class of overflow bugs caused by `em` compounding

### Negative / Trade-offs
- `data-markdown` requires an HTTP server — `file://` fails silently. This is documented in ARCH-001 and must be repeated in the README and CLAUDE.md.
- Raw HTML blocks inside `.md` files break pure-Markdown authoring (required for complex layouts). This is an acceptable tradeoff.
- Google Fonts CDN adds one extra network request; presentation requires internet access (same constraint as CDN reveal.js)
- Existing inline `em` font sizes across ~1,400 lines of `index.html` must all be migrated. This is a one-time cost, not ongoing.

### Risks
- **Risk**: Google Fonts blocked in some corporate environments. **Mitigation**: JetBrains Mono is already installed on many developer machines; the CSS stack fallback is `'Courier New', monospace`.
- **Risk**: reveal.js CDN URL becomes unavailable. **Mitigation**: CDN pinned to `@5.1.0`; offline fallback is download and serve locally (same as ARCH-001 mitigation).
- **Risk**: `examples/05-worktrees/` rename breaks existing bookmarks or links from the older slide content. **Mitigation**: The old `slides/` HTML content is being replaced anyway; no links in the new `.md` files will reference the old path.
- **Risk**: `data-separator="^\n---\n"` regex may conflict with YAML front matter or Markdown tables that start with `---`. **Mitigation**: YAML front matter is not used in these slides; table `---` rows are inside fences or mid-row and will not match the separator.

---

## Testing Strategy

- **Structural validation**: `python scripts/validate_slides.py` — checks file existence for all `.md` slide files and `examples/` directories. Run before every commit.
- **Overflow check**: `node scripts/check-overflow.js` via Puppeteer — run at 1920×1080 before sprint close (REQ-0005-NF1). Requires `puppeteer` (already installed per Sprint 6 confirmation).
- **Speaker notes coverage**: `python scripts/validate_slides.py` should gain a notes-coverage check (count `Notes:` occurrences vs. slide count). Programmer to add this check alongside the file-existence checks.
- **Manual smoke test**: Open `http://localhost:8080`, navigate all horizontal and vertical slides, press S for speaker notes on each slide.
- **Keyboard navigation**: Tab through all slides confirming heading hierarchy (h1 → h2 → h3) is maintained (REQ-0005-NF2).

---

## Implementation Notes for Programmer

Execute in this order. Do not skip steps — each validates the previous.

### Ordered Implementation Checklist

1. **Rename `examples/05-worktrees/` → `examples/07-worktrees/`**
   ```bash
   git mv examples/05-worktrees examples/07-worktrees
   ```
   Commit immediately so git tracks the rename (not delete + add).

2. **Create stub directories for new examples**
   ```bash
   mkdir examples/05-stacks examples/06-security
   touch examples/05-stacks/README.md examples/06-security/README.md
   ```
   These can be minimal stubs for now — just enough to pass `validate_slides.py`.

3. **Update `scripts/validate_slides.py`**
   Replace `REQUIRED_FILES` and `REQUIRED_DIRS` with the lists in this document.
   Run `python scripts/validate_slides.py` — it should fail for the missing slide `.md` files
   and pass for examples structure. Commit.

4. **Create `slides/` directory and all 14 stub `.md` files**
   Each stub needs at minimum: one `##` heading, one sentence of placeholder content,
   and a `Notes:` block with one sentence. This lets the pipeline validate end-to-end
   before real content is written.
   ```bash
   mkdir slides
   # for each NN-name.md:
   # echo "## Placeholder\n\nContent coming soon.\n\nNotes:\nPlaceholder notes." > slides/NN-name.md
   ```

5. **Rebuild `index.html`**
   Replace the existing file with the full skeleton defined in this document.
   Critical: include `RevealMarkdown` in the plugins array and load `markdown.js` from CDN.
   Test: `python -m http.server 8080` → confirm slides load and are navigable.

6. **Rewrite `assets/css/custom.css`**
   - Add CSS variable overrides at the top (Forest Green palette)
   - Migrate all `em` font sizes to `pt` using the reference table in this document
   - Replace all `#7ec8e3` and `rgba(126, 200, 227, …)` with `#4E9F3D` / `rgba(78, 159, 61, …)`
   Test: confirm background is `#191A19`, headings are green, text is `#E8E8E8`.

7. **Port slide content from `index.html` → `slides/NN-name.md`**
   Work section by section. For each section:
   a. Extract the HTML content from `index.html`
   b. Convert to Markdown where possible; keep raw HTML only for `.two-col`, `.tool-table`, `.callout`, `.stage-badge` wrappers
   c. Convert `<aside class="notes">` → `Notes:` delimiter
   d. Use `---` for horizontal slide breaks, `--` for vertical (sub-slide) breaks
   e. Test each file in the browser before moving to the next

8. **Write NEW slide content for Stages 6 and 7**
   - `slides/06-github-stacks.md` — five sub-slides per content outline in REQ-0005
   - `slides/07-security.md` — five sub-slides per content outline in REQ-0005
   - Populate `examples/05-stacks/README.md` and `examples/06-security/README.md`

9. **Update existing SVG diagrams in `assets/img/`**
   Change fill/stroke colors from blue tones to Forest Green palette.
   Priority: multi-agent diagram (used in Stage 5), worktrees diagram (now Appendix E).

10. **Run full validation suite**
    ```bash
    python scripts/validate_slides.py          # structural check
    node scripts/check-overflow.js             # overflow at 1920×1080
    ```
    Fix any failures before committing the sprint.

### Known Gotchas

- `data-markdown` is **silent** when loaded from `file://`. Always use `python -m http.server`.
- The `RevealMarkdown` plugin **must** appear before `RevealHighlight` in the plugins array, or code fences inside markdown slides will not be highlighted.
- `data-separator="^\n---\n"` — the regex anchors `^` to start-of-line in multiline mode. Both the line before and after `---` must be blank. A `---` at the top of a file (no preceding blank line) will not match — this is intentional for the first slide.
- When porting tables from HTML to Markdown, verify the `---` row separator in the table does not match the slide separator. The separator regex requires a leading blank line, so mid-table `---` rows are safe.
- `black.css` sets `--r-background-color` on `.reveal` not `body` — the CSS variable override on `:root` is sufficient, but verify in browser DevTools that the background applies.
- JetBrains Mono Google Fonts URL must use `display=swap` to avoid FOIT (flash of invisible text) on slow connections.

---

## ADRs

- ADR-003: Markdown files over HTML fragments for slide authoring (decision: markdown for content-first authoring, no build step)
- ADR-004: `black.css` base theme over moon.css or custom-from-scratch (decision: black.css minimizes override surface area for dark theme)
- ADR-005: Allow raw HTML blocks in `.md` files (decision: HTML blocks for CSS-class-dependent layouts; pure Markdown elsewhere)
- ADR-006: `pt` units over `em` for all font sizes (decision: `pt` for predictable revealjs scaling)
- ADR-007: Rename `examples/05-worktrees/` → `examples/07-worktrees/` (decision: renumber to match new slide deck ordering)
