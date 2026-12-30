"""
conftest.py

Pytest root configuration file. Defines shared fixtures that are
available to every test module in the project without requiring
explicit imports.

Purpose:
- Provide a Playwright browser instance for UI tests.
- Provide a Playwright page (browser tab/frame) for UI interactions.
- Provide an API request context for REST API tests.
- Centralise browser launch, page setup, and teardown logic so
  individual test files remain small and readable.

Reason:
- Fixtures avoid duplicating browser/page setup code in every test.
- Function-scoped fixtures give each test a fresh page instance,
  preventing state leakage between tests.
- Session-scoped Playwright instance avoids launching Playwright
  repeatedly.

Execution:
- pytest discovers this file automatically because it is named conftest.py.
- Fixtures are requested by test functions via parameter names
  (e.g., def test_example(page):).

Integration:
- Used by all tests under tests/ui/, tests/api/, and tests/e2e/.
- Reads configuration from config/settings.py.
"""

import pytest
from playwright.sync_api import sync_playwright
from config.settings import Settings


@pytest.fixture(scope="session")
def playwright():
    """
    Provide a Playwright instance for the entire test session.

    Yields:
        sync_playwright: The Playwright context manager object.

    Scope:
        session - Created once and shared across all tests to avoid
        the overhead of starting/stopping Playwright repeatedly.
    """
    # Start Playwright in synchronous mode.
    with sync_playwright() as p:
        yield p


@pytest.fixture
def browser(playwright):
    """
    Launch a browser instance for a single test.

    Args:
        playwright: The session-scoped Playwright fixture.

    Yields:
        browser: A launched Playwright browser object.

    Execution:
        - Reads BROWSER from settings (default: chromium).
        - Launches the browser in headless or headed mode based on
          the HEADLESS setting.
        - Closes the browser after the test finishes.

    Integration:
        - The page fixture depends on this fixture.
    """
    # Resolve the browser type dynamically (chromium, firefox, or webkit).
    browser_type = getattr(playwright, Settings.BROWSER, playwright.chromium)

    # Launch the browser. headless=True runs without a visible window.
    browser = browser_type.launch(headless=Settings.HEADLESS)

    # Make the browser available to the test.
    yield browser

    # Teardown: close the browser to free system resources.
    browser.close()


@pytest.fixture
def page(browser):
    """
    Create a new browser page (tab) for a single test.

    Args:
        browser: The browser fixture.

    Yields:
        page: A Playwright Page object representing one browser tab.

    Execution:
        - Creates an isolated browser context (cookies, storage are
          not shared between tests).
        - Opens a new page within that context.
        - Applies the default timeout from settings.
        - Closes the context after the test, ensuring cleanup.

    Scope:
        function - Each test gets a fresh page; no state carries over.

    Integration:
        - Used by UI tests in tests/ui/ and tests/e2e/.
    """
    # Isolated context prevents cookies/localStorage from leaking between tests.
    context = browser.new_context()

    # Open a new page/tab inside the context.
    page = context.new_page()

    # Apply the configured timeout (default 30000 ms) to all Playwright actions.
    page.set_default_timeout(Settings.TIMEOUT)

    # Yield the page to the test function.
    yield page

    # Teardown: close the context, which also closes the page.
    context.close()


@pytest.fixture
def api_request_context(playwright):
    """
    Provide an APIRequestContext for REST API tests.

    Args:
        playwright: The session-scoped Playwright fixture.

    Yields:
        APIRequestContext: A Playwright API request context object.

    Execution:
        - Creates a request context with the base URL from settings.
        - Disposes the context after the test session.

    Integration:
        - Used by API tests in tests/api/ and API clients in api/clients/.
    """
    # Create a lightweight HTTP client context for API calls.
    context = playwright.request.new_context(base_url=Settings.API_BASE_URL)

    # Provide the context to the test.
    yield context

    # Teardown: release the API request context resources.
    context.dispose()
