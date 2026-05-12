"""
Pytest configuration and shared fixtures
"""

import pytest
import sys
from pathlib import Path

# Add the server directory to Python path
server_dir = Path(__file__).parent.parent / "server"
sys.path.insert(0, str(server_dir))

# Configure pytest
pytest.main.pytestmark = pytest.mark.filterwarnings("ignore::DeprecationWarning")
