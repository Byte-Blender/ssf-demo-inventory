"""Ensure the repository root is importable when tests run via the `pytest` script.

GitHub Actions and the sandbox both invoke `pytest` directly, which does not add
the current directory to sys.path the way `python -m pytest` does.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
