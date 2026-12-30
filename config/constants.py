"""
config/constants.py

Hard-coded test constants used across the framework.

Purpose:
- Centralise expected usernames, passwords, URL fragments, and
  other fixed values used in assertions and navigation.

Reason:
- Avoids magic strings scattered through tests.
- Makes it obvious what values are expected (e.g. valid vs invalid
  credentials).
- Simplifies updates when the demo application changes.

Execution:
- Import constants and use them in tests:
  from config.constants import Constants
  Constants.VALID_USERNAME

Integration:
- Used by page objects and test classes for login credentials and
  URL validation.
"""


class Constants:
    """
    Fixed test constants.

    Attributes:
        VALID_USERNAME: Correct OrangeHRM demo username.
        VALID_PASSWORD: Correct OrangeHRM demo password.
        INVALID_USERNAME: Incorrect username for negative login tests.
        INVALID_PASSWORD: Incorrect password for negative login tests.
        DASHBOARD_URL_PART: URL fragment that confirms dashboard loaded.
        LOGIN_URL_PART: URL fragment that confirms login page is active.
        PIM_URL_PART: URL fragment for the PIM (employee) module.
        ADMIN_URL_PART: URL fragment for the Admin (user management) module.
    """

    # Valid credentials accepted by the OrangeHRM demo application.
    VALID_USERNAME = "Admin"
    VALID_PASSWORD = "admin123"

    # Invalid credentials used to verify error handling on login.
    INVALID_USERNAME = "wrongUser"
    INVALID_PASSWORD = "wrongPass"

    # URL fragment present after successful login to the dashboard.
    DASHBOARD_URL_PART = "/web/index.php/dashboard/index"

    # URL fragment present on the login page.
    LOGIN_URL_PART = "/web/index.php/auth/login"

    # URL fragment for the PIM (employee management) section.
    PIM_URL_PART = "/web/index.php/pim/viewEmployeeList"

    # URL fragment for the Admin (user management) section.
    ADMIN_URL_PART = "/web/index.php/admin/viewSystemUsers"
