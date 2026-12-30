"""
fixtures/browser_fixture.py

Additional browser-related pytest fixtures.

Purpose:
- Provide a simple boolean fixture indicating headless mode.

Reason:
- Some tests or utilities may need to know whether the browser is
  running headless without accessing Settings directly.

Execution:
- Request headless_browser in a test signature.

Integration:
- Complements the browser/page fixtures in conftest.py.
"""

import pytest


@pytest.fixture
def headless_browser():
    """
    Indicate whether tests run in headless mode.

    Returns:
        bool: True if the browser is headless.

    Execution:
        - Returns True as a static value; in a more advanced setup
          this could read from config.settings.Settings.HEADLESS.
    """
    return True
