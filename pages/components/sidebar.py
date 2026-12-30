"""
pages/components/sidebar.py

Page Object component for the application sidebar navigation.

Purpose:
- Encapsulate sidebar menu interactions used across multiple pages.

Reason:
- Sidebar navigation is repeated on dashboard, PIM, Admin, etc.
- Centralising the click menu action reduces duplication.

Execution:
- Instantiate with a Playwright Page: Sidebar(page).
- Call click_menu("PIM") to navigate to a module.

Integration:
- Can be composed into any page object that contains the sidebar.
"""

from playwright.sync_api import Page


class Sidebar:
    """
    Component object for the left sidebar navigation menu.

    Attributes:
        page: Playwright Page object.
        menu_items: Selector for all sidebar anchor links.
    """

    def __init__(self, page: Page):
        """
        Initialise the Sidebar component.

        Args:
            page: Playwright Page object bound to the current tab.

        Execution:
            - Stores the page reference and defines the menu locator.
        """
        self.page = page

        # Selector matching all anchor links inside the sidebar nav.
        self.menu_items = 'nav ul li a'

    def click_menu(self, text):
        """
        Click a sidebar menu item by its visible text.

        Args:
            text: The visible link text (e.g. "PIM", "Admin").

        Execution:
            - Constructs a dynamic selector using :has-text().
            - Clicks the matching sidebar item.
        """
        self.page.click(f'nav a:has-text("{text}")')
