# Stage 1: Prompting

> **Slide reference**: "Stage 1 — Prompting" in the main presentation

## Learning Objectives

By the end of this exercise you will:

1. Know how to use Claude Code for one-off questions and tasks
2. Understand what makes a prompt effective vs. vague
3. Know how to iterate on an answer rather than accepting the first draft
4. Recognize when prompting alone is no longer sufficient (→ move to Stage 2)

## Prerequisites

- Claude Code CLI installed and authenticated
- Any code editor or terminal

## Step-by-Step Instructions

### Step 1: Start a Claude Code session

```bash
claude
```

This opens an interactive Claude Code session. You can type prompts directly.

### Step 2: Try a basic prompt

Copy the contents of `prompts/01-basic-ask.md` and paste it into Claude Code.

What to notice:
- Claude reads the prompt and gives a direct answer
- It may ask clarifying questions or make assumptions — both are useful signals
- The first answer is a draft, not a final

### Step 3: Iterate on the answer

Read `prompts/02-iterate.md` for techniques to improve the first response.

Try at least one of:
- Ask Claude to explain its reasoning: "Why did you choose that approach?"
- Give a constraint: "Do the same thing but without using external libraries"
- Provide more context: "Here's the error message I'm seeing: ..."

### Step 4: Try a file-aware prompt

Instead of pasting code, point Claude at a file:

```bash
# From inside a Claude Code session:
# "Read the file examples/01-prompting/prompts/01-basic-ask.md and
#  tell me what type of task it's designed to demonstrate."
```

Notice how Claude reads the file without you pasting its contents. This is
the foundation of Stage 3 (Single Agent) — Claude working with your actual files.

### Step 5: Recognize the limits

Try something that requires multi-step coordination:

```
"Refactor all the error handling in this codebase to use a consistent pattern."
```

What happens? Claude may try, but without seeing your actual codebase and without
a clear spec, it will make guesses. That's the signal to move to Stage 2.

## Expected Output

- You asked Claude at least 3 questions
- You iterated on at least one answer
- You observed Claude reading a file without you pasting it
- You can articulate one situation where prompting alone isn't enough

## What's Next?

When you're comfortable with prompting, move to **Stage 2: Specification**.

```bash
cd ../02-specification
cat README.md
```
