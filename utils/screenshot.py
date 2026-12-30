"""
utils/screenshot.py

Screenshot capture utility.

Purpose:
- Capture full-page screenshots and save them to a folder.

Reason:
- Screenshots provide visual evidence of application state at the
  time of a test failure or milestone.
- Storing screenshots in reports/screenshots makes them available
  for CI artifacts and failure analysis.

Execution:
- Call Screenshot.capture(page, name) after an action or on failure.
- The screenshot is saved as <name>.png inside reports/screenshots.

Integration:
- Can be called from conftest hooks or test teardown logic.
- Referenced by reporting and failure analysis workflows.
"""

import os


class Screenshot:
    """
    Static utility class for capturing screenshots.

    Methods:
        capture: Take a full-page screenshot and save it to disk.
    """

    @staticmethod
    def capture(page, name, folder="reports/screenshots"):
        """
        Capture a full-page screenshot.

        Args:
            page: Playwright Page object.
            name: File name for the screenshot (without extension).
            folder: Destination directory (default: reports/screenshots).

        Returns:
            str: The absolute path to the saved screenshot file.

        Execution:
            - Creates the destination folder if it does not exist.
            - Calls page.screenshot with full_page=True to capture the
              entire page, not just the visible viewport.
            - Returns the file path so callers can log or attach it.

        Integration:
            - Used by test hooks and failure analysis to attach visual
              evidence to reports.
        """
        # Ensure the output directory exists before writing the file.
        os.makedirs(folder, exist_ok=True)

        # Build the full file path.
        path = os.path.join(folder, f"{name}.png")

        # Capture the entire page and save it as a PNG file.
        page.screenshot(path=path, full_page=True)

        # Return the path so the caller can reference the artifact.
        return path
