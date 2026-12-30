"""
utils/waits.py

Explicit wait helpers for Playwright UI automation.

Purpose:
- Encapsulate common waiting patterns so tests do not need to
  repeat wait logic.
- Encourage the use of auto-waiting instead of hard-coded sleeps.

Reason:
- Hard-coded sleeps (time.sleep) make tests slow and brittle.
- Playwright's auto-waiting plus explicit waits produce stable,
  fast tests.

Execution:
- Call Waits.wait_for_selector(page, selector) before interacting
  with an element that may take time to appear.
- Call Waits.wait_for_navigation(page) after navigation actions.

Integration:
- Used by page objects (login_page.py, dashboard_page.py, user_page.py).
"""

class Waits:
    """
    Static utility class for waiting on UI conditions.

    Methods:
        wait_for_selector: Wait until a selector is present in the DOM.
        wait_for_navigation: Wait until the page reaches network idle.
    """

    @staticmethod
    def wait_for_selector(page, selector, timeout=10000):
        """
        Wait for an element matching the selector to appear.

        Args:
            page: Playwright Page object.
            selector: CSS or Playwright selector string.
            timeout: Maximum time to wait in milliseconds (default 10000).

        Execution:
            - Delegates to Playwright's built-in wait_for_selector,
              which polls the DOM until the element is found or the
              timeout expires.
        """
        page.wait_for_selector(selector, timeout=timeout)

    @staticmethod
    def wait_for_navigation(page):
        """
        Wait until the page finishes loading and network is idle.

        Args:
            page: Playwright Page object.

        Execution:
            - Waits for the load state "networkidle", meaning there
              are no active network connections for at least 500 ms.
            - Useful after clicking links, buttons, or submitting forms.
        """
        page.wait_for_load_state("networkidle")
