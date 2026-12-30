# utils/CLAUDE.md

Guidance for shared framework utilities in `utils/`.

## Files

- `assertions.py` — `Assertions` static helpers: `assert_equal(actual, expected, message="")`, `assert_true(condition, message="")`, `assert_contains(text, substring, message="")`
- `data_generator.py` — `DataGenerator` static helpers: `random_string(length=8)`, `random_email()`, `random_user()`, `random_employee()`
- `logger.py` — `get_logger(name)`: configures a stdout `StreamHandler` at `INFO` level once per logger name to prevent duplicate handlers
- `screenshot.py` — `Screenshot.capture(page, name, folder="reports/screenshots")`: ensures `folder` exists, writes a full-page PNG `<name>.png`, and returns the file path
- `waits.py` — `Waits.wait_for_selector(page, selector, timeout=10000)` and `Waits.wait_for_navigation(page)` (calls `page.wait_for_load_state("networkidle")`)

## Conventions & Notes

- Keep `utils/` generic and independent of page objects, API clients, and test-specific constants.
- Use `get_logger(__name__)` for diagnostic logs; never log passwords, tokens, or `.env` keys.
- Use `Waits` rather than `time.sleep()`.
- **Minor implementation details**:
  - `Screenshot.capture()` returns `os.path.join(folder, f"{name}.png")` (a relative path when `folder` is relative, despite the docstring referring to an absolute path). It is not automatically wired into pytest failure hooks in `conftest.py`.
  - `DataGenerator.random_user()` always assigns password `"Password123!"` and an `@example.com` email.
