"""code_lens.lookup — codebase classification + lookup verbs.

This package is the sibling of `code_lens.repo`: it answers "what kind of project
is this?" / "where is X?" rather than "tell me about this repo."
"""

from __future__ import annotations

from code_lens.lookup.ast_scope import Scope, find_enclosing, list_symbols
from code_lens.lookup.classify import classify
from code_lens.lookup.grep_context import grep_with_context, render_grep_markdown
from code_lens.lookup.recent_outline import recent_with_outline, render_recent_markdown
from code_lens.lookup.render import render_classify_markdown

__all__ = [
    "classify",
    "find_enclosing",
    "grep_with_context",
    "list_symbols",
    "recent_with_outline",
    "render_classify_markdown",
    "render_grep_markdown",
    "render_recent_markdown",
    "Scope",
]
