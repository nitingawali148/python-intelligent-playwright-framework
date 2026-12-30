"""
tests/e2e/test_user_workflow.py

End-to-end UI tests for complete user workflows.

Purpose:
- Combine login, navigation, and validation into multi-step flows.
- Validate that a user can authenticate and reach Admin/PIM modules.

Reason:
- E2E tests verify that individual pages work together in a real
  user journey, not just in isolation.

Execution:
- Each test logs in via LoginPage, then performs navigation and
  assertions across DashboardPage and UserPage.

Pattern:
- Arrange: page fixture, page objects.
- Act: login, click menu items.
- Assert: URL fragments, error visibility, element presence.

Integration:
- Uses page fixture from conftest.py.
- Uses pages.login_page.LoginPage, pages.dashboard_page.DashboardPage.
- Uses config.constants and utils.assertions.Assertions.
"""

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from config.constants import Constants
from utils.assertions import Assertions


class TestUserWorkflow:
    """
    Test class covering end-to-end user navigation workflows.
    """

    def test_login_and_navigate_to_admin(self, page):
        """
        Verify a logged-in user can reach the Admin module.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and DashboardPage.

        Act:
            - Log in with valid credentials.
            - Click Admin via DashboardPage.

        Assert:
            - Dashboard loads.
            - URL contains the Admin path fragment.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        Assertions.assert_true(dashboard_page.is_loaded(), "Dashboard not loaded")
        dashboard_page.click_admin()
        Assertions.assert_true(
            Constants.ADMIN_URL_PART in page.url,
            "Admin page not loaded",
        )

    def test_login_and_navigate_to_pim(self, page):
        """
        Verify a logged-in user can reach the PIM module.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and DashboardPage.

        Act:
            - Log in with valid credentials.
            - Click PIM via DashboardPage.

        Assert:
            - URL contains the PIM path fragment.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_pim()
        Assertions.assert_true(
            Constants.PIM_URL_PART in page.url,
            "PIM page not loaded",
        )

    def test_full_login_logout_flow(self, page):
        """
        Verify the full login flow reaches the dashboard.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and DashboardPage.

        Act:
            - Log in with valid credentials.

        Assert:
            - DashboardPage.is_loaded() returns True.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        Assertions.assert_true(dashboard_page.is_loaded(), "Dashboard not loaded")

    def test_invalid_login_stays_on_login_page(self, page):
        """
        Verify invalid login keeps the user on the login page with an error.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage.

        Act:
            - Attempt login with wrong credentials.

        Assert:
            - Error message is displayed.
            - URL still contains the login path fragment.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("wrong", "wrong")
        Assertions.assert_true(login_page.is_error_displayed(), "Error should show")
        Assertions.assert_true(
            Constants.LOGIN_URL_PART in login_page.page.url,
            "Should stay on login page",
        )

    def test_dashboard_sidebar_items(self, page):
        """
        Verify both PIM and Admin sidebar items are visible after login.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in with valid credentials.

        Assert:
            - PIM and Admin sidebar links are visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        Assertions.assert_true(
            dashboard_page.page.is_visible(dashboard_page.sidebar_pim),
            "PIM missing",
        )
        Assertions.assert_true(
            dashboard_page.page.is_visible(dashboard_page.sidebar_admin),
            "Admin missing",
        )
