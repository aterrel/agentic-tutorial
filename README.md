# Agentic Workflow Tutorial

An interactive tutorial that walks developers through five stages of working with AI agents —
from basic prompting to full multi-agent orchestration with GitHub worktrees.

## Quickstart

```bash
# Start the local server (required — file:// breaks reveal.js)
python -m http.server 8080

# Open the presentation in your browser
open http://localhost:8080
```

Navigate with arrow keys. Press `S` for speaker notes. Press `O` for slide overview.

## Validate Your Setup

```bash
python scripts/validate_slides.py
```

Exit 0 means all required files are present.

## The Five Stages

| Stage | Topic | Example Dir | Time |
|-------|-------|-------------|------|
| 1 | Prompting | [examples/01-prompting](examples/01-prompting/README.md) | 10–15 min |
| 2 | Specification | [examples/02-specification](examples/02-specification/README.md) | 15–20 min |
| 3 | Single Agent | [examples/03-single-agent](examples/03-single-agent/README.md) | 20–30 min |
| 4 | Multi-Agent | [examples/04-multi-agent](examples/04-multi-agent/README.md) | 30–45 min |
| 5 | Worktrees | [examples/05-worktrees](examples/05-worktrees/README.md) | 30–45 min |

## Prerequisites

- [Claude Code CLI](https://docs.anthropic.com/claude-code) — installed and authenticated
- Python 3 — for the local server
- Git >= 2.5 — for Stage 5 worktrees
- A modern browser (Chrome, Firefox, Safari)

---

## About This Tutorial

This tutorial was built using the same agentic workflow it teaches.
The `agents/` directory contains the full multi-agent workflow used during development.

### How the Agentic Workflow Works

Specialized AI agents collaborate on the project:

- **Claude Manager** — Orchestrates everything. Runs `/go` and `/bootstrap`.
- **Product Manager** — Translates objectives into REQ documents.
- **Software Architect** — Designs system architecture (ARCH documents).
- **Programmer** — Implements features per the REQ + ARCH documents.
- **QA Agent** — Writes test plans and integration tests.
- **Tech Lead** — Reviews all sprint output (mandatory gate).

Agents communicate through structured documents stored in `agents/`.
Git commit prefixes (`[Prog]`, `[Arch]`, etc.) make the agent trail searchable.

---

## Appendix Sections

The presentation includes four reference appendices after the main tutorial:

| Appendix | Topic | Key Concepts |
|----------|-------|-------------|
| A | Tools Landscape | AI models, dev environment, databases, security tools |
| B | Skills | SKILL.md, frontmatter, skill registries, `agentskills.io` |
| C | Harnesses | Agent roles, document templates, sprint gates |
| D | MCPs | Model Context Protocol, server categories, Playwright demo |

Navigate to appendices: press `O` in the presentation for the slide overview grid.

---

## Repository Structure

```
agentic-tutorial/
├── index.html              # Presentation entry point (61 slides)
├── assets/
│   └── css/custom.css      # Theme overrides
├── examples/
│   ├── 01-prompting/       # Stage 1: prompts + iteration techniques
│   ├── 02-specification/   # Stage 2: PROJECT.md + CLAUDE.md starters
│   ├── 03-single-agent/    # Stage 3: task.md + checklist parser exercise
│   ├── 04-multi-agent/     # Stage 4: Programmer + QA Reviewer orchestration
│   └── 05-worktrees/       # Stage 5: parallel agent setup script
├── scripts/
│   └── validate_slides.py  # File structure validator
└── agents/                 # How this tutorial was built
    ├── requirements/        # REQ-NNNN.md feature specs
    ├── architecture/        # ARCH-NNN.md design docs
    ├── reviews/             # Tech Lead sprint reviews
    └── workflow/            # Agent role definitions
```

---

## Apply This Workflow to Your Own Project

Want to use this same multi-agent workflow on your project?

```bash
# 1. Copy the workflow infrastructure (or use as a GitHub template)
#    github.com/aterrel/agentic-project-starter

# 2. Fill in PROJECT.md — describe what you're building

# 3. Run /bootstrap in Claude Code — generates CLAUDE.md, REQs, ARCH, sprint backlog

# 4. Run /go each session — activates agents, executes sprint, runs TL review
```

The `agents/workflow/` directory in this repo contains all the agent role definitions.
Copy it into any project to get the full multi-agent system.

---

## Frequently Asked Questions

**Q: Do I need to follow all 5 stages?**
A: No. Start with Stage 2 (write a CLAUDE.md). That alone will pay for the time you spent on this tutorial. Add more stages as the complexity of your work grows.

**Q: Which stage should I start at?**
A: If you've never used Claude Code: Stage 1. If you already use it for ad-hoc tasks: Stage 2 or 3. If you're managing a multi-session project: Stage 3 or 4.

**Q: Can I use this with tools other than Claude Code?**
A: The concepts (specification, task documents, handoffs) are tool-agnostic. The specific slash commands (`/bootstrap`, `/go`) and the Agent tool pattern are Claude Code-specific.

**Q: How long does Stage 5 (worktrees) take to set up?**
A: The `examples/05-worktrees/setup.sh` does the git setup in ~10 seconds. The learning curve is understanding which tasks are good candidates for parallelization (~30 minutes of practice).

**Q: Where can I get help?**
A: Open a GitHub issue at `github.com/aterrel/agentic-tutorial`, or run `claude "help me with X"` inside any Claude Code session.
