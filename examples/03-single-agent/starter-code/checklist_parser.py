"""
Markdown checklist parser.

Parses GitHub-flavored markdown checklists and returns done/pending items.

Example input:
    - [x] Write the tests
    - [x] Implement the function
    - [ ] Get code review
    - [ ] Deploy to production

Example output:
    {
        "done": ["Write the tests", "Implement the function"],
        "pending": ["Get code review", "Deploy to production"]
    }
"""


def parse_checklist(text: str) -> dict:
    """
    Parse a Markdown checklist string and return done and pending items.

    Args:
        text: A string containing Markdown checklist items. Lines that are
              not checklist items (no leading '- [x]' or '- [ ]') are ignored.

    Returns:
        A dict with keys:
            "done"    — list of str, text of checked items
            "pending" — list of str, text of unchecked items

    Raises:
        NotImplementedError: This is a stub. Implement this function.
    """
    raise NotImplementedError("Implement parse_checklist in task.md")
