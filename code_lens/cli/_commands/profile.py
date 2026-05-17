"""``code-lens profile <path>`` — mechanical repo profile (shallow or deep).

Thin top-level shortcut for ``python -m code_lens.repo profile``. Returns the
same data and renderer; lives here so agents can hit ``code-lens profile .``
in one call alongside the ``classify`` / ``grep`` / ``recent`` verbs.
"""

# pylint: disable=duplicate-code  # verb-registration boilerplate

from __future__ import annotations

import argparse
from pathlib import Path

from code_lens.cli._output import emit_result
from code_lens.repo.errors import path_not_a_directory
from code_lens.repo.profile import profile_deep, profile_shallow
from code_lens.repo.render import render_profile_markdown


def cmd_profile(args: argparse.Namespace) -> int:
    """Handle the ``profile`` verb."""
    path = Path(args.path).resolve()
    if not path.is_dir():
        raise path_not_a_directory(path)
    basic = bool(getattr(args, "basic", False))
    if args.depth == "deep":
        data = profile_deep(path, basic=basic)
    else:
        data = profile_shallow(path, basic=basic)
    json_mode = bool(getattr(args, "json", False))
    if json_mode:
        emit_result({"ok": True, "data": data}, json_mode=True)
    else:
        emit_result(render_profile_markdown(data), json_mode=False)
    return 0


def register(sub: argparse._SubParsersAction) -> None:
    """Register the ``profile`` sub-command on *sub*."""
    p = sub.add_parser(
        "profile",
        help="Profile one repo (mechanical facts: pyproject, layout, deps, skills, …).",
    )
    p.add_argument("path", nargs="?", default=".", help="Path to the repo (default: cwd).")
    p.add_argument(
        "--depth",
        choices=["shallow", "deep"],
        default="shallow",
        help="shallow=top-level only; deep=walk submodules.",
    )
    p.add_argument(
        "--basic",
        action="store_true",
        help="Skip Tier-2 online fields (github_state, pypi_state).",
    )
    p.add_argument("--json", action="store_true", help="Emit structured JSON.")
    p.set_defaults(func=cmd_profile)
