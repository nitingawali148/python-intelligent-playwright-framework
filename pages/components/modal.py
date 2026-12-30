"""
pages/components/modal.py

Page Object component for modal dialogs.

Purpose:
- Encapsulate modal detection and dismissal.

Reason:
- Modals (pop-ups, confirmation dialogs) appear in several workflows.
- A reusable component keeps modal handling consistent.

Execution:
- Instantiate with a Playwright Page: Modal(page).
- Call is_visible() to check if a modal is present.
- Call close() to dismiss it with the Escape key.

Integration:
- Used when UI flows trigger confirmation or information dialogs.
"""

from playwright.sync_api import Page


class Modal:
    """
    Component object for modal dialogs.

    Attributes:
        page: Playwright Page object.
        modal_dialog: Selector for the modal container.
    """

    def __init__(self, page: Page):
        """
        Initialise the Modal component.

        Args:
            page: Playwright Page object bound to the current tab.

        Execution:
            - Stores the page reference and defines the modal selector.
        """
        self.page = page

        # Selector for the OrangeHRM modal dialog container.
        self.modal_dialog = '.oxd-dialog'

    def is_visible(self):
        """
        Check whether a modal dialog is currently visible.

        Returns:
            bool: True if the modal element is visible.

        Execution:
            - Delegates to Playwright's is_visible check.
        """
        return self.page.is_visible(self.modal_dialog)

    def close(self):
        """
        Close the modal by pressing the Escape key.

        Execution:
            - Sends the Escape key to the page, which dismisses most
              standard modal dialogs.
        """
        self.page.keyboard.press("Escape")
