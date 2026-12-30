"""
pages/user_page.py

Page Object Model class for the OrangeHRM Admin (user management) page.

Purpose:
- Encapsulate locators and actions for adding users through the Admin UI.
- Support filling the user form and saving the record.

Reason:
- User management is a core workflow; centralising its selectors in one
  class keeps tests maintainable if the form layout changes.

Execution:
- Instantiate with a Playwright Page: UserPage(page).
- Call navigate() to open the Admin URL.
- Call click_add(), fill_user_form(...), click_save() to create a user.

Integration:
- Used by tests/ui/test_user_management.py and tests/e2e/* workflow tests.
"""

from playwright.sync_api import Page
from config.settings import Settings
from utils.waits import Waits


class UserPage:
    """
    Page object representing the Admin user management page.

    Attributes:
        page: Playwright Page object.
        add_button: Selector for the Add button.
        username_input: Selector for the username field.
        role_dropdown: Selector for the user role dropdown.
        employee_name_input: Selector for the employee name hint field.
        status_dropdown: Selector for the status dropdown.
        password_input: Selector for the password field.
        confirm_password_input: Selector for the confirm password field.
        save_button: Selector for the Save button.
        success_toast: Selector for the success notification banner.
    """

    def __init__(self, page: Page):
        """
        Initialise the UserPage with a browser page.

        Args:
            page: Playwright Page object bound to the current tab.

        Execution:
            - Stores the page reference.
            - Defines selectors for every field in the Add User form.
        """
        self.page = page

        # Button to open the Add User form.
        self.add_button = 'button:has-text("Add")'

        # Username input field (placeholder-based locator).
        self.username_input = 'input[placeholder="Username"]'

        # Role dropdown control.
        self.role_dropdown = 'div[class*="oxd-select-text-input"]'

        # Employee name auto-complete hint field.
        self.employee_name_input = 'input[placeholder="Type for hints..."]'

        # Status dropdown control (Enabled/Disabled).
        self.status_dropdown = 'div[class*="oxd-select-text-input"]'

        # Password input field.
        self.password_input = 'input[type="password"]'

        # Confirm password input field.
        self.confirm_password_input = 'input[type="password"]'

        # Save button to submit the form.
        self.save_button = 'button:has-text("Save")'

        # Success toast banner shown after a successful save.
        self.success_toast = '.oxd-toast-content--success'

    def navigate(self):
        """
        Open the Admin (user management) page URL.

        Execution:
            - Combines BASE_URL with the Admin URL path fragment.
            - Waits for network idle so the table and Add button load.
        """
        self.page.goto(f"{Settings.BASE_URL}{Settings.ADMIN_URL_PART}")
        Waits.wait_for_navigation(self.page)

    def click_add(self):
        """
        Click the Add button to open the user creation form.

        Execution:
            - Clicks the Add button; the form should appear in a modal
              or new section.
        """
        self.page.click(self.add_button)

    def fill_user_form(self, username, role, employee_name, status, password):
        """
        Fill all fields in the Add User form.

        Args:
            username: Value for the username field.
            role: Role option to select from the dropdown.
            employee_name: Employee name to associate with the user.
            status: Status option (Enabled/Disabled).
            password: Password to set and confirm.

        Execution:
            - Fills username, selects role and status, enters employee
              name, fills password and confirmation.
            - Note: Dropdown selection via text click is a simplified
              approach; production frameworks may use more robust
              select handling.
        """
        self.page.fill(self.username_input, username)
        self.page.click(self.role_dropdown)
        self.page.click(f'text={role}')
        self.page.fill(self.employee_name_input, employee_name)
        self.page.click(f'text={status}')
        self.page.fill(self.password_input, password)
        self.page.fill(self.confirm_password_input, password)

    def click_save(self):
        """
        Click the Save button to submit the user form.

        Execution:
            - Submits the form; a success toast should appear if valid.
        """
        self.page.click(self.save_button)

    def get_success_message(self):
        """
        Retrieve the success toast message text.

        Returns:
            str: The inner text of the success notification banner.

        Execution:
            - Reads the success_toast element after a save action.
        """
        return self.page.inner_text(self.success_toast)
