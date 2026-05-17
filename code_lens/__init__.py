"""code-lens — 1-call inspection verbs for agent skills (results-side of the kata loop)."""

from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _v


def _resolve_version() -> str:
    """Resolve the installed-distribution version of ``code-lens-cli``.

    Falls back to ``0.0.0+local`` for editable installs without metadata.
    """
    try:
        return _v("code-lens-cli")
    except PackageNotFoundError:
        return "0.0.0+local"  # pragma: no cover  — editable install without metadata


__version__ = _resolve_version()

__all__ = ["__version__"]
