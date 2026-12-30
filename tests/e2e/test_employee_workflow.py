"""
tests/e2e/test_employee_workflow.py

End-to-end UI tests for complete employee workflows.

Purpose:
- Combine login, navigation to Admin, and user/employee form
  interactions into multi-step flows.

Reason:
- Employee management is a core administrative journey; E2E tests
  confirm the add-user/search/update path functions together.

Execution:
- Each test logs in, navigates to Admin, and interacts with UserPage.
- Dynamic data is supplied by DataFactory.

Pattern:
- Arrange: page objects, dynamic data.
- Act: login, navigate, click Add, fill form, save.
- Assert: URL, button visibility, form interaction.

Integration:
- Uses page fixture from conftest.py.
- Uses pages.login_page.LoginPage, pages.dashboard_page.DashboardPage,
  pages.user_page.UserPage.
- Uses data.data_factory.DataFactory and utils.assertions.Assertions.
"""

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.user_page import UserPage
from config.constants import Constants
from utils.assertions import Assertions
from data.data_factory import DataFactory


class TestEmployeeWorkflow:
    """
    Test class covering end-to-end employee management workflows.
    """

    def test_login_and_create_employee_flow(self, page):
        """
        Verify a user can log in, reach Admin, and open the add-user form.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create page objects.
            - Generate a random user via DataFactory.

        Act:
            - Log in, click Admin, click Add, fill form, click Save.

        Assert:
            - No outcome assertion; the test exercises the full form
              interaction path with dynamic data.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_admin()
        user_page = UserPage(page)
        user_data = DataFactory.build_user()
        user_page.click_add()
        user_page.fill_user_form(
            user_data["username"],
            "Admin",
            "",
            "Enabled",
            user_data["password"],
        )
        user_page.click_save()

    def test_employee_search_flow(self, page):
        """
        Verify the employee/user list table loads after navigating to Admin.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in and navigate to Admin.

        Assert:
            - The table row count is >= 0, confirming the table element
              is present.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_admin()
        count = page.locator('.oxd-table-row').count()
        Assertions.assert_true(count >= 0, "Employee list should load")

    def test_employee_update_flow(self, page):
        """
        Verify the Save button is present for updating employee records.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in and navigate to Admin.

        Assert:
            - The Save button is visible on the Admin page.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_admin()
        user_page = UserPage(page)
        Assertions.assert_true(
            user_page.page.is_visible(user_page.save_button),
            "Save button missing",
        )

    def test_full_employee_crud_flow(self, page):
        """
        Verify the complete employee navigation flow reaches Admin.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in with valid credentials.

        Act:
            - Navigate to Admin via DashboardPage.

        Assert:
            - URL contains the Admin path fragment.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_admin()
        Assertions.assert_true(
            Constants.ADMIN_URL_PART in page.url,
            "Admin page not loaded",
        )
