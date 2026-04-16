"""Tests for parse_checklist. Do not modify this file."""
import pytest
from checklist_parser import parse_checklist


def test_basic_checklist():
    text = """
- [x] Write the tests
- [x] Implement the function
- [ ] Get code review
- [ ] Deploy to production
"""
    result = parse_checklist(text)
    assert result["done"] == ["Write the tests", "Implement the function"]
    assert result["pending"] == ["Get code review", "Deploy to production"]


def test_empty_string():
    result = parse_checklist("")
    assert result == {"done": [], "pending": []}


def test_all_done():
    text = "- [x] One\n- [x] Two\n- [x] Three\n"
    result = parse_checklist(text)
    assert result["done"] == ["One", "Two", "Three"]
    assert result["pending"] == []


def test_all_pending():
    text = "- [ ] Alpha\n- [ ] Beta\n"
    result = parse_checklist(text)
    assert result["done"] == []
    assert result["pending"] == ["Alpha", "Beta"]


def test_ignores_non_checklist_lines():
    text = """
# My Checklist

Some prose here.

- [x] Real item
- [ ] Another real item
- Regular bullet (not a checklist item)
"""
    result = parse_checklist(text)
    assert result["done"] == ["Real item"]
    assert result["pending"] == ["Another real item"]


def test_preserves_item_text():
    text = "- [x] Item with `code` and **bold** text\n"
    result = parse_checklist(text)
    assert result["done"] == ["Item with `code` and **bold** text"]


def test_uppercase_x_is_checked():
    # GitHub treats [X] the same as [x]
    text = "- [X] Uppercase done\n- [x] Lowercase done\n"
    result = parse_checklist(text)
    assert len(result["done"]) == 2
    assert result["pending"] == []
