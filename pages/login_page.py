"""
pages/login_page.py

Page Object Model class for the OrangeHRM login page.

Purpose:
- Encapsulate all locators and actions related to the login form.
- Hide Playwright implementation details from tests so tests read
  like business actions (e.g. login_page.login(...)).

Reason:
- Page Object Model separates UI structure from test logic.
- If the login form changes, only this class needs updating.

Execution:
- Instantiate with a Playwright Page: LoginPage(page).
- Call navigate() to open the login URL.
- Call login(username, password) to fill and submit the form.

Integration:
- Used by tests/ui/test_login.py and tests/e2e/* workflow tests.
- Depends on config.settings for BASE_URL and utils.waits for navigation.
"""

from playwright.sync_api import Page
from config.settings import Settings
from utils.waits import Waits


class LoginPage:
    """
    Page object representing the OrangeHRM login page.

    Attributes:
        page: Playwright Page object for browser interaction.
        username_input: Selector for the username field.
        password_input: Selector for the password field.
        login_button: Selector for the submit button.
        error_message: Selector for the error alert text.
    """

    def __init__(self, page: Page):
        """
        Initialise the LoginPage with a browser page.

        Args:
            page: Playwright Page object bound to the current tab.

        Execution:
            - Stores the page reference for use in all methods.
            - Defines locators as instance variables so they can be
              reused across methods.
        """
        self.page = page

        # Locator for the username text input (OrangeHRM uses name="username").
        self.username_input = 'input[name="username"]'

        # Locator for the password text input (OrangeHRM uses name="password").
        self.password_input = 'input[name="password"]'

        # Locator for the submit button (type="submit" on the login form).
        self.login_button = 'button[type="submit"]'

        # Locator for the error message displayed after failed login.
        self.error_message = '.oxd-alert-content-text'

    def navigate(self):
        """
        Open the login page URL in the browser.

        Execution:
            - Uses page.goto to load Settings.BASE_URL.
            - Waits for network idle to ensure the page is interactive.
        """
        self.page.goto(Settings.BASE_URL)
        Waits.wait_for_navigation(self.page)

    def enter_username(self, username):
        """
        Type a username into the username field.

        Args:
            username: The username string to enter.

        Execution:
            - Clears and types into the username input using Playwright fill.
        """
        self.page.fill(self.username_input, username)

    def enter_password(self, password):
        """
        Type a password into the password field.

        Args:
            password: The password string to enter.

        Execution:
            - Clears and types into the password input using Playwright fill.
        """
        self.page.fill(self.password_input, password)

    def click_login(self):
        """
        Click the login button to submit the form.

        Execution:
            - Clicks the submit button identified by self.login_button.
        """
        self.page.click(self.login_button)

    def login(self, username, password):
        """
        Perform the full login flow: enter credentials and submit.

        Args:
            username: Username for authentication.
            password: Password for authentication.

        Execution:
            - Calls enter_username, enter_password, then click_login.
            - Waits for navigation after submission so the next page
              is ready before returning control to the test.

        Integration:
            - Centralises the login sequence so tests do not repeat
              fill/click/wait steps.
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        Waits.wait_for_navigation(self.page)

    def get_error_message(self):
        """
        Retrieve the visible error message text, if any.

        Returns:
            str: The error message text, or an empty string if none
                 is displayed.

        Execution:
            - Checks visibility first to avoid throwing when no error
              is present.
            - Returns inner text of the error element when visible.
        """
        if self.page.is_visible(self.error_message):
            return self.page.inner_text(self.error_message)
        return ""

    def is_error_displayed(self):
        """
        Check whether an error message is currently visible.

        Returns:
            bool: True if the error element is visible, False otherwise.

        Execution:
            - Delegates to Playwright's is_visible locator check.
        """
        return self.page.is_visible(self.error_message)
