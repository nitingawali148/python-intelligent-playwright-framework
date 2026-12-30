"""
tests/ui/test_login.py

UI tests for the OrangeHRM login functionality.

Purpose:
- Validate the login page behavior with valid and invalid credentials.
- Ensure form fields, buttons, and error messages work correctly.

Reason:
- Login is the entry point for all authenticated UI tests; its
  reliability is critical to the whole suite.

Execution:
- Each test method follows Arrange-Act-Assert:
  Arrange: instantiate LoginPage and navigate.
  Act: perform login or interaction.
  Assert: verify URL, error visibility, or element presence.

Pattern:
- Page Object Model: all UI interactions go through LoginPage.
- Assertions via utils.assertions.Assertions.

Integration:
- Uses page fixture from conftest.py (function-scoped browser page).
- Uses config.constants for credentials and URL fragments.
"""

from pages.login_page import LoginPage
from config.constants import Constants
from utils.assertions import Assertions


class TestLogin:
    """
    Test class covering login page scenarios.

    Methods test valid login, invalid credentials, empty fields,
    page elements, and button text.
    """

    def test_valid_login(self, page):
        """
        Verify successful login redirects to the dashboard.

        Args:
            page: Playwright Page fixture from conftest.py.

        Arrange:
            - Create LoginPage and navigate to the login URL.

        Act:
            - Log in with valid username and password.

        Assert:
            - The current URL contains the dashboard path fragment.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)
        Assertions.assert_true(
            Constants.DASHBOARD_URL_PART in login_page.page.url,
            "Dashboard not loaded after valid login",
        )

    def test_invalid_username(self, page):
        """
        Verify an error is shown when the username is invalid.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Act:
            - Log in with an invalid username and valid password.

        Assert:
            - An error message is displayed on the page.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.INVALID_USERNAME, Constants.VALID_PASSWORD)
        Assertions.assert_true(login_page.is_error_displayed(), "Error not shown")

    def test_invalid_password(self, page):
        """
        Verify an error is shown when the password is invalid.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Act:
            - Log in with valid username and invalid password.

        Assert:
            - An error message is displayed.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, Constants.INVALID_PASSWORD)
        Assertions.assert_true(login_page.is_error_displayed(), "Error not shown")

    def test_empty_username(self, page):
        """
        Verify an error is shown when the username is left blank.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Act:
            - Log in with an empty username and valid password.

        Assert:
            - An error message is displayed.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("", Constants.VALID_PASSWORD)
        Assertions.assert_true(login_page.is_error_displayed(), "Error not shown")

    def test_empty_password(self, page):
        """
        Verify an error is shown when the password is left blank.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Act:
            - Log in with valid username and empty password.

        Assert:
            - An error message is displayed.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login(Constants.VALID_USERNAME, "")
        Assertions.assert_true(login_page.is_error_displayed(), "Error not shown")

    def test_both_fields_empty(self, page):
        """
        Verify an error is shown when both fields are blank.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Act:
            - Log in with empty username and empty password.

        Assert:
            - An error message is displayed.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("", "")
        Assertions.assert_true(login_page.is_error_displayed(), "Error not shown")

    def test_page_title(self, page):
        """
        Verify the login page title contains OrangeHRM.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Assert:
            - The page title includes the text "OrangeHRM".
        """
        login_page = LoginPage(page)
        login_page.navigate()
        title = login_page.page.title()
        Assertions.assert_contains(title, "OrangeHRM", "Wrong page title")

    def test_logo_visible(self, page):
        """
        Verify the OrangeHRM logo is visible on the login page.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Assert:
            - The branding logo element is visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        Assertions.assert_true(
            login_page.page.is_visible('.oxd-topbar-header-branding'),
            "Logo not visible",
        )

    def test_username_field_exists(self, page):
        """
        Verify the username input field is present.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Assert:
            - The username input locator is visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        Assertions.assert_true(
            login_page.page.is_visible(login_page.username_input),
            "Username field missing",
        )

    def test_password_field_exists(self, page):
        """
        Verify the password input field is present.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Assert:
            - The password input locator is visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        Assertions.assert_true(
            login_page.page.is_visible(login_page.password_input),
            "Password field missing",
        )

    def test_login_button_exists(self, page):
        """
        Verify the login button is present.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Assert:
            - The login button locator is visible.
        """
        login_page = LoginPage(page)
        login_page.navigate()
        Assertions.assert_true(
            login_page.page.is_visible(login_page.login_button),
            "Login button missing",
        )

    def test_login_button_text(self, page):
        """
        Verify the login button displays the expected text.

        Args:
            page: Playwright Page fixture.

        Arrange:
            - Create LoginPage and navigate.

        Assert:
            - The button inner text contains "Login".
        """
        login_page = LoginPage(page)
        login_page.navigate()
        text = login_page.page.inner_text(login_page.login_button)
        Assertions.assert_contains(text, "Login", "Wrong button text")
