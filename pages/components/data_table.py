"""
pages/components/data_table.py

Page Object component for HTML data tables.

Purpose:
- Encapsulate common table operations (row count, cell text).

Reason:
- Tables appear in user lists, employee lists, and audit logs.
- Reusable table helpers keep list-validation tests concise.

Execution:
- Instantiate with a Playwright Page: DataTable(page).
- Call row_count() to know how many records are shown.
- Call get_cell_text(row, column) to read a specific cell.

Integration:
- Used by tests that validate list contents (users, employees).
"""

from playwright.sync_api import Page


class DataTable:
    """
    Component object for data tables.

    Attributes:
        page: Playwright Page object.
        table_rows: Selector for table row elements.
    """

    def __init__(self, page: Page):
        """
        Initialise the DataTable component.

        Args:
            page: Playwright Page object bound to the current tab.

        Execution:
            - Stores the page reference and defines the row locator.
        """
        self.page = page

        # Selector for rows in the OrangeHRM data table.
        self.table_rows = '.oxd-table-row'

    def row_count(self):
        """
        Return the number of table rows currently rendered.

        Returns:
            int: Count of matching row elements.

        Execution:
            - Uses Playwright locator.count() to count DOM matches.
        """
        return self.page.locator(self.table_rows).count()

    def get_cell_text(self, row_index, column_index):
        """
        Retrieve the text of a specific table cell.

        Args:
            row_index: Zero-based index of the row.
            column_index: Zero-based index of the cell within the row.

        Returns:
            str: The inner text of the targeted cell.

        Execution:
            - Locates the row by index, then the cell (td) by index,
              and reads its inner text.
        """
        row = self.page.locator(self.table_rows).nth(row_index)
        return row.locator("td").nth(column_index).inner_text()
