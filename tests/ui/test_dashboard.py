"""
tests/ui/test_dashboard.py

UI tests for the OrangeHRM dashboard page.

Purpose:
- Verify the dashboard loads after successful login.
- Validate sidebar navigation to PIM and Admin modules.

Reason:
- The dashboard is the post-login landing page; confirming its state
  is the foundation for all subsequent UI flows.

Execution:
- Each test logs in via LoginPage, then asserts dashboard elements
  or navigates to other modules via DashboardPage.

Pattern:
- Page Object Model: LoginPage for authentication, DashboardPage for
  dashboard-specific actions.
- Assertions via utils.assertions.Assertions.

Integration:
- Uses page fixture from conftest.py.
- Uses config.constants for credentials and URL fragments.
"""

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from config.constants import Constants
from utils.assertions import Assertions


class TestDashboard:
    """
    Test class covering dashboard load and navigation scenarios.
    """

    def test_dashboard_loads_after_login(self, page):
        """
        Verify the dashboard page loads after valid login.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and DashboardPage.
            - Navigate to login and authenticate with valid creds.

        Act:
            - Instantiate DashboardPage on the current page.

        Assert:
            - DashboardPage.is_loaded() returns True (URL matches).
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        Assertions.assert_true(dashboard_page.is_loaded(), "Dashboard not loaded")

    def test_dashboard_header_visible(self, page):
        """
        Verify the Dashboard heading is visible after login.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in with valid credentials.

        Act:
            - Instantiate DashboardPage.

        Assert:
            - The dashboard header element is visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        Assertions.assert_true(
            dashboard_page.page.is_visible(dashboard_page.dashboard_header),
            "Dashboard header missing",
        )

    def test_sidebar_pim_visible(self, page):
        """
        Verify the PIM sidebar menu item is visible on the dashboard.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in with valid credentials.

        Act:
            - Instantiate DashboardPage.

        Assert:
            - The PIM sidebar link is visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        Assertions.assert_true(
            dashboard_page.page.is_visible(dashboard_page.sidebar_pim),
            "PIM menu missing",
        )

    def test_sidebar_admin_visible(self, page):
        """
        Verify the Admin sidebar menu item is visible on the dashboard.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in with valid credentials.

        Act:
            - Instantiate DashboardPage.

        Assert:
            - The Admin sidebar link is visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        Assertions.assert_true(
            dashboard_page.page.is_visible(dashboard_page.sidebar_admin),
            "Admin menu missing",
        )

    def test_navigate_to_pim(self, page):
        """
        Verify clicking PIM navigates to the employee list page.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in with valid credentials.

        Act:
            - Click the PIM menu item via DashboardPage.

        Assert:
            - The URL contains the PIM path fragment.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_pim()
        Assertions.assert_true(
            Constants.PIM_URL_PART in dashboard_page.page.url,
            "PIM page not loaded",
        )

    def test_navigate_to_admin(self, page):
        """
        Verify clicking Admin navigates to the user management page.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in with valid credentials.

        Act:
            - Click the Admin menu item via DashboardPage.

        Assert:
            - The URL contains the Admin path fragment.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_admin()
        Assertions.assert_true(
            Constants.ADMIN_URL_PART in dashboard_page.page.url,
            "Admin page not loaded",
        )

    def test_dashboard_url(self, page):
        """
        Verify the browser URL is on the dashboard after login.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in with valid credentials.

        Assert:
            - page.url contains the dashboard path fragment.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        Assertions.assert_true(
            Constants.DASHBOARD_URL_PART in page.url,
            "Not on dashboard",
        )
