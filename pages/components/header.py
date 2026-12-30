"""
pages/components/header.py

Page Object component for the application header.

Purpose:
- Encapsulate shared header elements (logo, user dropdown) that
  appear on multiple pages.

Reason:
- Components avoid duplicating locators across page objects.
- Header is a common navigation region used in many UI tests.

Execution:
- Instantiate with a Playwright Page: Header(page).
- Call is_logo_visible() to confirm branding is present.

Integration:
- Can be composed into any page object that contains the header.
"""

from playwright.sync_api import Page


class Header:
    """
    Component object for the top application header.

    Attributes:
        page: Playwright Page object.
        logo: Selector for the brand logo.
        user_dropdown: Selector for the logged-in user menu.
    """

    def __init__(self, page: Page):
        """
        Initialise the Header component.

        Args:
            page: Playwright Page object bound to the current tab.

        Execution:
            - Stores the page reference and defines header locators.
        """
        self.page = page

        # Selector for the OrangeHRM brand logo in the top bar.
        self.logo = '.oxd-topbar-header-branding'

        # Selector for the user account dropdown trigger.
        self.user_dropdown = '.oxd-topbar-header-autocomplete'

    def is_logo_visible(self):
        """
        Check whether the logo is visible on the page.

        Returns:
            bool: True if the logo element is visible.

        Execution:
            - Delegates to Playwright's is_visible check on the logo
              selector.
        """
        return self.page.is_visible(self.logo)
