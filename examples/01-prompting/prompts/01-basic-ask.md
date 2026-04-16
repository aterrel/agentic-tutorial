# Prompt 1: Basic Ask

Copy this prompt into a Claude Code session to get started.

---

## The Prompt

```
I have a list of user records in JSON format. Each record has a "name", "email",
and "created_at" (ISO 8601 timestamp). I want to:

1. Filter records where the email domain is "example.com"
2. Sort the remaining records by created_at, oldest first
3. Return just the names as a list

Can you write a Python function that does this? Include a short docstring.
```

---

## What to Look For

- Does Claude produce a working function?
- Does it include a docstring as requested?
- Does it handle edge cases (empty list, malformed email)?
- Is the code style something you'd accept in a PR?

---

## Follow-Up Questions to Try

After getting the first answer, try one of these:

- "Add type annotations to the function signature."
- "Make it work with both a list of dicts and a list of dataclasses."
- "What happens if created_at is missing from a record? Handle that case."
- "Write a unit test for this function using pytest."

---

## The Point

Notice that you're in a dialogue. The first answer is a starting point.
Each follow-up sharpens it. This is the core prompting loop.

When you find yourself re-explaining context every time you open a new session,
that's the signal to move to **Stage 2: Specification** — where you write the
context down once and Claude reads it automatically every session.
