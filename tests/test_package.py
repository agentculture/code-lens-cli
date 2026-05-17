"""Package-level smoke test."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError

import code_lens
from code_lens import _resolve_version


def test_version_is_a_nonempty_string() -> None:
    assert isinstance(code_lens.__version__, str)
    assert code_lens.__version__


def test_resolve_version_returns_installed_dist_version(monkeypatch) -> None:
    monkeypatch.setattr(
        "code_lens._v",
        lambda name: (
            "9.9.9"
            if name == "code-lens-cli"
            else (_ for _ in ()).throw(PackageNotFoundError(name))
        ),
    )
    assert _resolve_version() == "9.9.9"


def test_resolve_version_local_fallback_when_nothing_resolves(monkeypatch) -> None:
    """Editable install without metadata: returns the local sentinel."""

    def always_missing(name: str) -> str:
        raise PackageNotFoundError(name)

    monkeypatch.setattr("code_lens._v", always_missing)
    assert _resolve_version() == "0.0.0+local"
