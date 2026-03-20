"""Pytest configuration for Phase 2 integration tests."""

import sys
from pathlib import Path


TESTS_ROOT = Path(__file__).resolve().parent
CODE_ROOT = TESTS_ROOT.parent / "code"
if str(CODE_ROOT) not in sys.path:
    sys.path.insert(0, str(CODE_ROOT))
