# pages/CLAUDE.md

Guidance for Page Object Model (POM) classes in `pages/` and reusable UI components in `pages/components/`.

## Files

- `login_page.py` — `LoginPage(page: Page)`: `navigate()`, `enter_username()`, `enter_password()`, `click_login()`, `login()`, `get_error_message()`, `is_error_displayed()`
- `dashboard_page.py` — `DashboardPage(page: Page)`: `is_loaded()`, `get_header_text()`, `click_pim()`, `click_admin()`
- `user_page.py` — `UserPage(page: Page)`: `navigate()`, `click_add()`, `fill_user_form()`, `click_save()`, `get_success_message()`
- `components/header.py` — `Header(page: Page)`: `is_logo_visible()`
- `components/sidebar.py` — `Sidebar(page: Page)`: `click_menu(text)`
- `components/modal.py` — `Modal(page: Page)`: `is_visible()`, `close()` (sends `Escape`)
- `components/data_table.py` — `DataTable(page: Page)`: `row_count()`, `get_cell_text(row_index, column_index)`

## Conventions

- Keep one page class per file (`*_page.py`) and lowercase filenames in `pages/components/`.
- Encapsulate Playwright interactions inside page/component methods; tests should call POM actions rather than raw selectors.
- Use `Settings` (`BASE_URL`, `DASHBOARD_URL_PART`, `ADMIN_URL_PART`) for URLs and `Waits.wait_for_navigation(self.page)` (`utils/waits.py`) after navigation/login actions. Never use `time.sleep()`.
- For **new** locators, prefer Playwright role-based and label-based locators (`get_by_role`, `get_by_label`) and avoid brittle XPath per `.github/copilot-instructions.md`.

## Known Implementation Quirks

- Existing page classes store CSS/text selector strings on `self` and call `self.page.fill()`, `self.page.click()`, `self.page.is_visible()`, and `self.page.inner_text()`.
- **`UserPage` selector collisions**:
  - `role_dropdown` and `status_dropdown` both use `'div[class*="oxd-select-text-input"]'`, and `fill_user_form()` does not open `status_dropdown` before clicking `f'text={status}'`.
  - `password_input` and `confirm_password_input` both use `'input[type="password"]'`.
  - Handle multi-match locators carefully (e.g., `.nth(...)` or specific labels) if modifying `UserPage`.
- **Uncomposed components**: `Header`, `Sidebar`, `Modal`, and `DataTable` are not currently instantiated inside `LoginPage`, `DashboardPage`, or `UserPage`.
- **`DataTable` cell tag**: `DataTable.get_cell_text()` queries `"td"` inside `.oxd-table-row`, whereas OrangeHRM's grid renders cells as `div.oxd-table-cell` rather than `<td>`.
