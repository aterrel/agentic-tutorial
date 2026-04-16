# HANDOFF: Software Architect → Programmer
# Topic: All REQs — Sprint 1 Full Implementation
# Date: 2026-04-15

---

## What Was Completed

- REQ-0001 (Interactive Presentation) defined with 8 functional + 3 non-functional requirements and 7 acceptance criteria
- REQ-0002 (Tutorial Example Stage Directories) defined with 8 functional + 3 non-functional requirements and 7 acceptance criteria
- ARCH-001 (Overall System Architecture) created: static site, reveal.js CDN, 5 example directories, Python validator
- No backend, no build pipeline, no database — intentionally minimal
- Key technical decision documented: CDN-only reveal.js, HTML fragments, two-digit directory prefix numbering

---

## What You Need to Do

### Task 1: Create `index.html` — reveal.js skeleton
Get a working presentation in the browser before adding content. Use jsDelivr CDN for reveal.js 5.x.
Confirm it renders by running `python -m http.server 8080` and opening `http://localhost:8080`.

**Critical gotcha**: `data-markdown` fails silently when loading from `file://`. Always use an HTTP server.

### Task 2: Create all `slides/` fragments
Create these files (HTML fragments, each with one or more `<section>` elements):
- `slides/00-title.html` — Title, author, table of contents
- `slides/01-prompting.html` — Stage 1: concept + try-it slide
- `slides/02-specification.html` — Stage 2: concept + try-it slide
- `slides/03-single-agent.html` — Stage 3: concept + try-it slide
- `slides/04-multi-agent.html` — Stage 4: concept + try-it slide
- `slides/05-worktrees.html` — Stage 5: concept + diagram + try-it slide (REQ-0001-F5: must include ASCII/visual diagram)
- `slides/99-conclusion.html` — Wrap-up and next steps

Each stage section must have: (1) title slide, (2) concept slide with speaker notes, (3) "Try It" slide linking to `examples/NN-*/`.

### Task 3: Create all five `examples/` directories
See REQ-0002 for exact file requirements. Create them in this order (1→5) since each builds on the previous conceptually:

1. `examples/01-prompting/README.md` + `prompts/01-basic-ask.md` + `prompts/02-iterate.md`
2. `examples/02-specification/README.md` + `PROJECT.md.starter` + `CLAUDE.md.starter`
3. `examples/03-single-agent/README.md` + `task.md` + `starter-code/` (empty or minimal)
4. `examples/04-multi-agent/README.md` + `CLAUDE.md`
5. `examples/05-worktrees/README.md` + `setup.sh`

### Task 4: Create `scripts/validate_slides.py`
Use Python stdlib only (`pathlib`, `sys`). Check that all required files from ARCH-001 exist.
Exit 0 on success, exit 1 with descriptive error messages on failure.

### Task 5: Create root `README.md`
Document: how to start the server, what the tutorial covers, prerequisites (Claude Code CLI, git ≥ 2.5, Python 3, browser), and the `file://` gotcha.

---

## Relevant Files

| File | Status | Notes |
|------|--------|-------|
| `agents/requirements/REQ-0001.md` | Complete | Read before building slides |
| `agents/requirements/REQ-0002.md` | Complete | Read before building examples |
| `agents/architecture/ARCH-001.md` | Complete | Primary implementation guide |
| `CLAUDE.md` | Complete | Understand the overall project context |
| `agents/workflow/agents.md` | Complete | Agent conventions and commit prefixes |

---

## Open Questions / Decisions Needed

- [ ] Should slides be `.html` fragments or `.md` (Markdown) files? ARCH-001 suggests HTML; decide based on reveal.js `data-markdown` behavior you observe.
- [ ] Should `examples/04-multi-agent/CLAUDE.md` reference a specific sub-agent pattern from `agents/workflow/agents.md`, or be self-contained? Recommend self-contained for learner clarity.
- [ ] Should `examples/05-worktrees/setup.sh` be executable and include `git init` + worktree creation, or just the worktree commands assuming a git repo exists?

---

## Acceptance Criteria (from REQ documents)

**REQ-0001 — Presentation:**
- [ ] AC-1: `index.html` opens in Chrome/Firefox/Safari with no build step, reveal.js controls visible
- [ ] AC-2: Navigate forward/backward through 5+ stage sections with arrow keys
- [ ] AC-3: Press `S` on concept slides → speaker notes popup with explanatory text
- [ ] AC-4: "Try It" link on each stage slide → path to corresponding `examples/NN-*/`
- [ ] AC-5: Syntax-highlighted code block on at least one slide per stage
- [ ] AC-6: Works at 1280×800 with no horizontal scroll or overlapping elements
- [ ] AC-7: Stage 5 slide includes visual diagram of parallel worktrees + sub-agents

**REQ-0002 — Example Directories:**
- [ ] AC-1: `ls examples/` returns exactly 5 directories: 01–05
- [ ] AC-2: `examples/01-prompting/README.md` — self-contained, learner can start immediately
- [ ] AC-3: `examples/02-specification/README.md` — learner produces a populated `CLAUDE.md`
- [ ] AC-4: `examples/03-single-agent/README.md` — learner runs autonomous Claude Code session
- [ ] AC-5: `examples/04-multi-agent/README.md` — learner observes sub-agent invocation
- [ ] AC-6: `examples/05-worktrees/README.md` — learner creates worktree + runs two Claude instances
- [ ] AC-7: `python scripts/validate_slides.py` exits 0 when all required files exist

---

## Context / Notes

- This is a meta-tutorial: the project was built using the agentic workflow it teaches. The commit history is part of the story. Write clear commit messages.
- The audience is developers who know how to code but are new to agentic AI workflows. Don't over-explain git or Python; do explain Claude Code concepts.
- reveal.js jsDelivr CDN: `https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/`
- Highlight plugin: `https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/highlight/`

---

*From: Software Architect (Claude Manager — bootstrap)*
*To: Programmer*
*Next step: Read ARCH-001, then create `index.html` and confirm it renders in the browser before writing any slide content.*
