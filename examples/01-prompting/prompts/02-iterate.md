# Prompt 2: Iteration Techniques

These techniques turn a mediocre first answer into a great one.

---

## Technique 1: Ask for Reasoning

After any answer, ask:

```
Why did you choose that approach? What alternatives did you consider?
```

This reveals assumptions Claude made. Sometimes the assumption is wrong.
When it is, you now know exactly what to correct.

---

## Technique 2: Add a Constraint

```
That works, but our codebase uses only the standard library — no third-party packages.
Rewrite it without using [library Claude used].
```

Constraints produce more targeted solutions than open-ended requests.

---

## Technique 3: Give an Example

```
Here's an example of the input I'll be passing in:

[{"name": "Alice", "email": "alice@example.com", "created_at": "2024-01-15T10:30:00Z"},
 {"name": "Bob", "email": "bob@other.com", "created_at": "2024-02-01T08:00:00Z"}]

And the expected output for this input should be: ["Alice"]

Does your function produce that?
```

Concrete examples eliminate ambiguity faster than any description.

---

## Technique 4: Ask for a Test

```
Write a pytest test for that function. Include at least one edge case.
```

Asking Claude to write the test often reveals gaps in the implementation.
Claude will sometimes catch its own bugs this way.

---

## Technique 5: Ask Claude to Critique Its Own Output

```
What's the weakest part of this solution? What would you change if you had more time?
```

This often surfaces issues before you have to find them yourself.

---

## When to Stop Iterating

Move on when:
- The function does what you need
- You've seen at least one test pass
- You understand why it works (not just that it works)

If you're still unsatisfied after 3–4 iterations, the task is probably too complex
for pure prompting. Consider writing a `task.md` (Stage 3) or a spec (Stage 2).
