# task.md — Implement Markdown Checklist Parser

## Context

Read these files before starting:
- `starter-code/checklist_parser.py` — stub with docstring; implement this
- `starter-code/test_checklist.py` — tests you must make pass; do not modify them

## Your Task

1. Implement the `parse_checklist(text: str) -> dict` function in
   `starter-code/checklist_parser.py`.

   The function receives a Markdown string containing a GitHub-flavored checklist:
   ```markdown
   - [x] Done item one
   - [x] Done item two
   - [ ] Pending item
   - [ ] Another pending item
   ```

   It must return a dict with two keys:
   - `"done"`: list of strings — text of checked items (without `- [x] ` prefix)
   - `"pending"`: list of strings — text of unchecked items (without `- [ ] ` prefix)

2. Run the tests to verify your implementation:
   ```bash
   python -m pytest starter-code/test_checklist.py -v
   ```

3. Fix any failures. Do not modify the test file.

4. Once all tests pass, add a brief inline comment explaining the regex you used.

## Done When

- [ ] `starter-code/checklist_parser.py` no longer contains `raise NotImplementedError`
- [ ] `python -m pytest starter-code/test_checklist.py -v` exits with code 0
- [ ] All 5+ test cases pass (including edge cases for empty input and mixed items)
- [ ] The implementation is < 30 lines of code (not counting the docstring)

## Constraints

- Use only Python standard library (no third-party packages)
- Do not modify `starter-code/test_checklist.py`
- The function signature must remain `parse_checklist(text: str) -> dict`
