# HANDOFF: Software Architect → Programmer
# Topic: ARCH-002 — Markdown-First Slide Pipeline
# Date: 2026-04-16

---

## What Was Completed

- **ARCH-002** written: full architecture for the markdown-first slide pipeline
  (see `agents/architecture/ARCH-002.md`)
- All decisions from REQ-0005 have been resolved and documented:
  - Markdown loading mechanism (reveal.js `data-markdown` CDN plugin)
  - Slide separator convention (`---` horizontal, `--` vertical, `Notes:` for speaker notes)
  - HTML-in-Markdown strategy (allow raw HTML blocks for CSS-class components)
  - Full `index.html` skeleton with all 14 slide files wired up
  - Forest Green palette CSS variable overrides defined
  - `black.css` base theme replacing `moon.css`
  - JetBrains Mono font import via Google Fonts
  - Font size migration plan (`em` → `pt`)
  - `examples/` directory restructure with rename and new stubs
  - `validate_slides.py` updated `REQUIRED_FILES` and `REQUIRED_DIRS` lists

---

## What You Need to Do

Work through the **ordered implementation checklist** in ARCH-002 §Implementation Notes.
Do not skip steps — each step validates the previous one.

### Step 1: Rename the worktrees example directory
```bash
git mv examples/05-worktrees examples/07-worktrees
git commit -m "[Prog] rename examples/05-worktrees → examples/07-worktrees"
```

### Step 2: Create stub directories for new examples
```bash
mkdir examples/05-stacks examples/06-security
touch examples/05-stacks/README.md examples/06-security/README.md
```
Minimal `README.md` stubs are fine — just a `# Stage N — Name` heading and one sentence.

### Step 3: Update `scripts/validate_slides.py`
Replace `REQUIRED_FILES` and `REQUIRED_DIRS` with the lists in ARCH-002 §Key Interfaces
(`validate_slides.py` section). Run `python scripts/validate_slides.py` — expect it to
fail on missing `slides/` files (that's expected at this stage). Commit.

### Step 4: Create `slides/` directory with 14 stub `.md` files
One file per section (see module structure in ARCH-002). Each stub must have:
- One `##` heading
- One sentence placeholder body
- A `Notes:` block with one sentence
This lets the pipeline round-trip end-to-end before real content is written.

### Step 5: Rebuild `index.html`
Replace the existing monolith with the full skeleton from ARCH-002 §Key Interfaces.
Include `RevealMarkdown` plugin (critical — see gotchas below).
Verify with `python -m http.server 8080`.

### Step 6: Rewrite `assets/css/custom.css`
Apply Forest Green CSS variable overrides and migrate all `em` → `pt` font sizes.
Use the reference table and variable definitions in ARCH-002 §Key Interfaces.

### Step 7: Port existing slide content from `index.html` → `slides/NN-name.md`
Work section by section. For each:
- Extract HTML from `index.html`
- Convert to Markdown where possible
- Keep raw HTML only for `.two-col`, `.tool-table`, `.callout`, `.stage-badge` wrappers
- Convert `<aside class="notes">` → `Notes:` delimiter
- Test in browser before moving to next section

### Step 8: Write new slide content for Stages 6 and 7
- `slides/06-github-stacks.md` — 5 sub-slides (badge intro, what are stacked PRs, why agentic, workflow with CC, try it)
- `slides/07-security.md` — 5 sub-slides (badge intro, operational safety, code review, skill trust, try it)
- Populate `examples/05-stacks/README.md` and `examples/06-security/README.md` with full hands-on instructions

### Step 9: Update SVG diagrams
Recolor existing diagrams in `assets/img/` from blue tones to Forest Green palette.

### Step 10: Run full validation
```bash
python scripts/validate_slides.py
node scripts/check-overflow.js
```

---

## Critical Gotchas

1. **`data-markdown` fails on `file://`** — always use `python -m http.server 8080`.
   Never open `index.html` directly in the browser for testing.

2. **Plugin order matters** — `RevealMarkdown` must appear before `RevealHighlight`
   in the `plugins: [...]` array, or code fences in markdown slides won't be highlighted.

3. **`---` slide separator requires blank lines on both sides** — a `---` table row
   mid-file is safe (it won't have a preceding blank line), but a `---` at the very
   top of a file will not trigger a slide break either (no preceding blank line). The
   first slide in each file does not need a leading `---`.

---

## Relevant Files

| File | Purpose |
|------|---------|
| `agents/architecture/ARCH-002.md` | Primary implementation guide — read this first |
| `agents/requirements/REQ-0005.md` | Full overhaul spec and content outline |
| `agents/architecture/ARCH-001.md` | Original architecture (context only) |
| `index.html` | The monolith being replaced |
| `assets/css/custom.css` | The CSS being rewritten |
| `scripts/validate_slides.py` | The validator being updated |

---

## Acceptance Criteria to Verify Before Handing Off to QA

- [ ] `python scripts/validate_slides.py` exits 0
- [ ] `http://localhost:8080` opens; all 14 sections navigable with arrow keys
- [ ] Background is `#191A19`; headings are `#4E9F3D`; no moon theme colors visible
- [ ] Speaker notes appear on every slide (press S)
- [ ] `slides/06-github-stacks.md` and `slides/07-security.md` have full content
- [ ] `examples/05-stacks/README.md` and `examples/06-security/README.md` have full hands-on instructions
- [ ] `examples/07-worktrees/` exists (renamed from `05-worktrees/`)
- [ ] `node scripts/check-overflow.js` reports 0 overflow slides

---

*From: Software Architect*
*To: Programmer*
*Next step: Read ARCH-002 §Implementation Notes in full, then execute the checklist in order.*
