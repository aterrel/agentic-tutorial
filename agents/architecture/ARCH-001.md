# ARCH-001: Overall System Architecture — agentic-workflow-tutorial

**Status**: Approved
**Created**: 2026-04-15
**Author**: Software Architect (Claude Manager — bootstrap)
**REQ Reference**: REQ-0001, REQ-0002
**Approved By**: Tech Lead (Sprint 1 bootstrap review, 2026-04-15)

---

## Overview

The agentic-workflow-tutorial is a fully static educational project. There is no backend,
no database, and no build pipeline. The system consists of two parts: (1) a reveal.js HTML
presentation served from `index.html`, and (2) five self-contained example directories
under `examples/`. A Python validation script provides basic correctness checking.

---

## Context

This is a tutorial project, not a product. Complexity must be kept to the absolute minimum
so learners can focus on the agentic workflow concepts being taught rather than fighting
tooling. The presentation itself is a meta-example: it was built using the same agentic
workflow it teaches, so the development process is part of the documentation.

---

## Design

### High-Level Component Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     Learner's Browser                        │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  index.html                                          │   │
│  │  ├── reveal.js (CDN)                                 │   │
│  │  ├── reveal-highlight plugin (CDN)                   │   │
│  │  └── slides/*.html  (local fragments)               │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  Learner navigates slides → follows "Try It" links          │
│                           ↓                                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  examples/  (file system, opened in terminal/editor) │   │
│  │  ├── 01-prompting/       README.md + prompts/        │   │
│  │  ├── 02-specification/   README.md + starters        │   │
│  │  ├── 03-single-agent/    README.md + task.md         │   │
│  │  ├── 04-multi-agent/     README.md + CLAUDE.md       │   │
│  │  └── 05-worktrees/       README.md + setup.sh        │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  scripts/validate_slides.py  (run from terminal)     │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Module Structure

```
agentic-workflow-tutorial/
├── index.html              # Presentation entry point
├── slides/
│   ├── 00-title.html       # Title + overview
│   ├── 01-prompting.html   # Stage 1 slides
│   ├── 02-specification.html
│   ├── 03-single-agent.html
│   ├── 04-multi-agent.html
│   ├── 05-worktrees.html
│   └── 99-conclusion.html
├── examples/
│   ├── 01-prompting/
│   │   ├── README.md
│   │   └── prompts/
│   │       ├── 01-basic-ask.md
│   │       └── 02-iterate.md
│   ├── 02-specification/
│   │   ├── README.md
│   │   ├── PROJECT.md.starter
│   │   └── CLAUDE.md.starter
│   ├── 03-single-agent/
│   │   ├── README.md
│   │   ├── task.md
│   │   └── starter-code/
│   ├── 04-multi-agent/
│   │   ├── README.md
│   │   └── CLAUDE.md
│   └── 05-worktrees/
│       ├── README.md
│       └── setup.sh
├── assets/
│   ├── css/custom.css      # reveal.js theme overrides
│   └── img/                # Diagrams and screenshots
├── scripts/
│   └── validate_slides.py  # Validates required files exist
└── agents/                 # Multi-agent workflow (not tutorial content)
```

### Key Interfaces

**index.html structure:**
```html
<!DOCTYPE html>
<html>
<head>
  <!-- reveal.js CSS from CDN -->
</head>
<body>
  <div class="reveal">
    <div class="slides">
      <!-- Each <section> is one slide or slide group -->
      <section data-markdown="slides/00-title.md"></section>
      <section data-markdown="slides/01-prompting.md"></section>
      <!-- ... -->
    </div>
  </div>
  <!-- reveal.js JS from CDN, initialized with plugins -->
  <script>Reveal.initialize({...})</script>
</body>
</html>
```

**validate_slides.py interface:**
```python
# Exit 0 if all required paths exist; exit 1 with error messages otherwise
REQUIRED_PATHS = [
    "index.html",
    "examples/01-prompting/README.md",
    "examples/02-specification/README.md",
    "examples/03-single-agent/README.md",
    "examples/04-multi-agent/README.md",
    "examples/05-worktrees/README.md",
]
```

### Data Flow

```
Learner opens index.html
  → Browser fetches reveal.js from CDN
  → reveal.js loads slide fragments from slides/*.html (or .md)
  → Slides render in browser; learner navigates with arrow keys
  → "Try It" link in slide → learner opens examples/NN-*/ in terminal
  → Learner follows README.md → runs Claude Code with provided prompts/tasks
  → Optional: learner runs `python scripts/validate_slides.py` to verify setup
```

---

## Key Design Decisions

1. **CDN-only reveal.js (no npm/node_modules)**: Eliminates build steps entirely. Learner
   prerequisites are: a browser and a text editor. Trade-off: requires internet access to
   view presentation; mitigated by noting this in the README and offering an offline
   fallback (download reveal.js locally if needed).

2. **Slides as HTML fragments, not a monolithic file**: Each stage lives in its own
   `slides/NN-*.html` file, making parallel editing by multiple agents trivial. reveal.js
   supports `data-markdown` and `data-src` for this pattern.

3. **Example directories are numbered with two-digit prefix**: `01-`, `02-`, ... ensures
   correct alphabetical ordering in `ls` output and file pickers without needing a config
   file.

4. **No JavaScript framework for slides**: reveal.js already provides everything needed.
   Adding React or Vue would make the project harder to understand and contribute to.

5. **Python for validation script**: Python 3 is pre-installed on all Mac/Linux systems.
   No pip installs required for the validator — only stdlib (`os`, `sys`, `pathlib`).

---

## Consequences

### Positive
- Zero build pipeline: learner can open `index.html` directly from disk or a simple HTTP server
- Each component (slides, examples, validation) is independently modifiable
- Programmer and QA can work on different stages in parallel (different files)
- Low maintenance burden — no dependencies to upgrade except reveal.js CDN version

### Negative / Trade-offs
- CDN dependency means offline use requires a manual step to download reveal.js
- No hot reload — learner must refresh browser manually after editing slides
- Slide transitions and advanced layouts require raw HTML rather than Markdown

### Risks
- reveal.js CDN URL may change — pin to a specific version URL (e.g., `https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/`)
- Browser security restrictions may block `data-markdown` when loading from `file://` — document that learners should use `python -m http.server` to avoid this

---

## Testing Strategy

- **Unit**: `scripts/validate_slides.py` checks file existence — run in CI or manually
- **Integration**: Manual browser test — open presentation, navigate all slides, click all "Try It" links
- **Example walkthrough**: QA agent follows each `examples/NN-*/README.md` end-to-end
- **No automated browser tests in v1** — adds complexity without clear benefit for a tutorial project

---

## Implementation Notes for Programmer

1. **Start with `index.html`** — get a working reveal.js skeleton with one or two placeholder slides. Confirm it renders before adding all content.
2. **Use reveal.js 5.x from jsDelivr CDN** — example:
   ```
   https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.css
   https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.js
   ```
3. **Create all five `examples/` directories with `README.md` before adding detailed content** — this lets QA validate structure immediately.
4. **Slides first, then examples** — the slide content defines what each example needs to demonstrate.
5. **For `slides/05-worktrees.html`** — include an ASCII diagram of parallel worktrees; see REQ-0001-F5.
6. **`validate_slides.py`** must use only Python stdlib — no `pip install` required.
7. **Known gotcha**: `data-markdown` in reveal.js fails silently when loading from `file://`. Always test with `python -m http.server 8080` and document this in the root `README.md`.

---

## ADRs

- ADR-001: CDN-only reveal.js over local npm install (decision: CDN for zero build complexity)
- ADR-002: HTML fragments over monolithic index.html (decision: fragments for parallel editability)
