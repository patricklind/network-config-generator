"""
Basic test classes
"""
import pytest

# Skip the entire test suite when optional runtime dependencies are not available
pytest.importorskip("flask")
pytest.importorskip("flask_testing")
pytest.importorskip("selenium")
pytest.importorskip("celery")
pytest.importorskip("flask_sqlalchemy")
pytest.importorskip("sqlalchemy")

from tests.base import BaseFlaskTest, BaseFlaskLiveServerTest
