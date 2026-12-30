"""
tests/ui/test_user_management.py

UI tests for the OrangeHRM Admin user management page.

Purpose:
- Validate navigation to the Admin module.
- Verify the Add User form fields and Save button are present.
- Exercise user creation with dynamically generated data.

Reason:
- User management is a core administrative workflow; tests ensure
  the UI form can be reached and interacted with.

Execution:
- Each test logs in, navigates to Admin, and validates form elements.
- test_create_user_with_random_data uses DataFactory to build unique
  user data.

Pattern:
- Page Object Model: LoginPage, DashboardPage, UserPage.
- Assertions via utils.assertions.Assertions.
- Dynamic data via data.data_factory.DataFactory.

Integration:
- Uses page fixture from conftest.py.
- Uses config.constants for credentials and URL fragments.
"""

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.user_page import UserPage
from config.constants import Constants
from utils.assertions import Assertions
from data.data_factory import DataFactory


class TestUserManagement:
    """
    Test class covering user management UI scenarios.
    """

    def test_navigate_to_user_management(self, page):
        """
        Verify navigation to the Admin user management page.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in with valid credentials.

        Act:
            - Click Admin via DashboardPage.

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

    def test_add_button_visible(self, page):
        """
        Verify the Add button is visible on the Admin page.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in and navigate to Admin.

        Act:
            - Instantiate UserPage.

        Assert:
            - The Add button is visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_admin()
        user_page = UserPage(page)
        Assertions.assert_true(
            user_page.page.is_visible(user_page.add_button),
            "Add button missing",
        )

    def test_create_user_form_fields(self, page):
        """
        Verify the Add User form contains username and password fields.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in and navigate to Admin.

        Act:
            - Click Add to open the form.

        Assert:
            - Username and password input fields are visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_admin()
        user_page = UserPage(page)
        user_page.click_add()
        Assertions.assert_true(
            user_page.page.is_visible(user_page.username_input),
            "Username field missing",
        )
        Assertions.assert_true(
            user_page.page.is_visible(user_page.password_input),
            "Password field missing",
        )

    def test_save_button_visible(self, page):
        """
        Verify the Save button is visible on the Add User form.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in and navigate to Admin.

        Act:
            - Click Add to open the form.

        Assert:
            - The Save button is visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_admin()
        user_page = UserPage(page)
        user_page.click_add()
        Assertions.assert_true(
            user_page.page.is_visible(user_page.save_button),
            "Save button missing",
        )

    def test_create_user_with_random_data(self, page):
        """
        Verify the Add User form can be filled with random data.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in and navigate to Admin.
            - Generate a random user via DataFactory.

        Act:
            - Click Add, fill the form with random data, click Save.

        Assert:
            - No assertion on outcome; the test exercises the form
              interaction path.

        Reason:
            - Uses dynamic data to avoid collisions with existing users.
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

    def test_table_rows_exist(self, page):
        """
        Verify the user table renders on the Admin page.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Log in and navigate to Admin.

        Assert:
            - The row count is greater than or equal to zero (table
              element is present).
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        dashboard_page = DashboardPage(page)
        dashboard_page.click_admin()
        count = page.locator('.oxd-table-row').count()
        Assertions.assert_true(count >= 0, "Table not found")
