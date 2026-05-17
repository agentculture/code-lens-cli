"""Entrypoint for ``python -m code_lens``."""

from __future__ import annotations

import sys

from code_lens.cli import main

if __name__ == "__main__":
    sys.exit(main())
