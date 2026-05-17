"""``code-lens explain`` — placeholder verb.

See :mod:`code_lens.cli._commands.learn` for why the verbs are stubs. ``explain``
will eventually print docs for a given topic / command path; today it prints
an honest "not yet implemented" line.
"""

# pylint: disable=duplicate-code  # intentional: three stub verbs share the same structure

from __future__ import annotations

import argparse

from code_lens import __version__
from code_lens.cli._output import emit_result

_TEXT = "code-lens explain — not yet implemented; code-lens is greenfield. See CLAUDE.md."


def _json_payload() -> dict[str, object]:
    return {
        "tool": "code-lens",
        "version": __version__,
        "status": "greenfield",
        "verb": "explain",
        "message": _TEXT,
    }


def cmd_explain(args: argparse.Namespace) -> int:
    """Handle the ``explain`` verb — print status and return 0."""
    json_mode = bool(getattr(args, "json", False))
    if json_mode:
        emit_result(_json_payload(), json_mode=True)
    else:
        emit_result(_TEXT, json_mode=False)
    return 0


def register(sub: argparse._SubParsersAction) -> None:
    """Register the ``explain`` sub-command on *sub*."""
    p = sub.add_parser("explain", help="Explain a code-lens topic or command (stub).")
    p.add_argument("--json", action="store_true", help="Emit structured JSON.")
    p.set_defaults(func=cmd_explain)
