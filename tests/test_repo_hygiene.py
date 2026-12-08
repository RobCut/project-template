"""Data policy guard: no data files or non-synthetic tyre files in the repo."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {
    "data", ".git", ".venv", "node_modules", "build", "dist", ".pytest_cache", ".ruff_cache",
}
FORBIDDEN_SUFFIXES = {".mat", ".tdx"}


def _files():
    for path in ROOT.rglob("*"):
        if path.is_file() and not (set(path.relative_to(ROOT).parts) & SKIP_DIRS):
            yield path


def test_no_forbidden_data_files():
    bad = [p for p in _files() if p.suffix.lower() in FORBIDDEN_SUFFIXES]
    assert not bad, f"data files must not be committed: {bad}"


def test_tir_files_only_in_fixtures():
    fixtures = ROOT / "tests" / "fixtures"
    bad = [p for p in _files() if p.suffix.lower() == ".tir" and fixtures not in p.parents]
    assert not bad, f".tir files are allowed only in tests/fixtures/: {bad}"
