"""
Basic test classes
"""
import importlib.util
import pytest

# Skip the entire test suite when required third-party packages (e.g. Flask)
# are unavailable in the execution environment. This keeps collection from
# failing with ImportError before any tests can run.
_missing = [
    pkg
    for pkg in (
        "flask",
        "flask_testing",
        "flask_sqlalchemy",
        "selenium",
    )
    if importlib.util.find_spec(pkg) is None
]

if _missing:
    pytest.skip(
        "Skipping tests because dependencies are missing: %s" % ", ".join(_missing),
        allow_module_level=True,
    )

from tests.base import BaseFlaskTest, BaseFlaskLiveServerTest
