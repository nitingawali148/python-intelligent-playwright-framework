"""
pages/dashboard_page.py

Page Object Model class for the OrangeHRM dashboard page.

Purpose:
- Encapsulate dashboard validation and navigation to PIM/Admin.
- Verify that login succeeded by checking URL and page elements.

Reason:
- Dashboard is the landing page after authentication; confirming it
  loaded is the first assertion in most UI tests.

Execution:
- Instantiate with a Playwright Page: DashboardPage(page).
- Call is_loaded() to verify navigation succeeded.
- Call click_pim() or click_admin() to navigate to modules.

Integration:
- Used by tests/ui/test_dashboard.py and tests/e2e/* workflow tests.
"""

from playwright.sync_api import Page
from config.settings import Settings
from utils.waits import Waits


class DashboardPage:
    """
    Page object representing the OrangeHRM dashboard.

    Attributes:
        page: Playwright Page object.
        dashboard_header: Selector for the Dashboard heading.
        sidebar_pim: Selector for the PIM menu item.
        sidebar_admin: Selector for the Admin menu item.
        welcome_user: Selector for the user dropdown in the header.
    """

    def __init__(self, page: Page):
        """
        Initialise the DashboardPage with a browser page.

        Args:
            page: Playwright Page object bound to the current tab.

        Execution:
            - Stores the page reference.
            - Defines locators for the dashboard header and sidebar
              menu items.
        """
        self.page = page

        # Selector for the main "Dashboard" heading (h6 element).
        self.dashboard_header = 'h6:has-text("Dashboard")'

        # Selector for the PIM link in the left sidebar.
        self.sidebar_pim = 'nav a:has-text("PIM")'

        # Selector for the Admin link in the left sidebar.
        self.sidebar_admin = 'nav a:has-text("Admin")'

        # Selector for the logged-in user dropdown in the top bar.
        self.welcome_user = '.oxd-topbar-header-autocomplete'

    def is_loaded(self):
        """
        Verify the browser is on the dashboard page.

        Returns:
            bool: True if the current URL contains the dashboard path.

        Execution:
            - Compares page.url against Constants.DASHBOARD_URL_PART.
        """
        return Settings.DASHBOARD_URL_PART in self.page.url

    def get_header_text(self):
        """
        Retrieve the visible text of the dashboard header.

        Returns:
            str: The inner text of the dashboard header element.

        Execution:
            - Uses Playwright inner_text on the dashboard_header locator.
        """
        return self.page.inner_text(self.dashboard_header)

    def click_pim(self):
        """
        Click the PIM menu item in the sidebar.

        Execution:
            - Clicks the PIM link and waits for navigation to complete.
            - Navigates to the employee management module.
        """
        self.page.click(self.sidebar_pim)
        Waits.wait_for_navigation(self.page)

    def click_admin(self):
        """
        Click the Admin menu item in the sidebar.

        Execution:
            - Clicks the Admin link and waits for navigation to complete.
            - Navigates to the user management module.
        """
        self.page.click(self.sidebar_admin)
        Waits.wait_for_navigation(self.page)
