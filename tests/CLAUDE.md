# tests/CLAUDE.md

Guidance for all test suites (`tests/ui/`, `tests/api/`, `tests/e2e/`, `tests/unit/`).

## Suite Layout & Counts

`pytest.ini` sets `testpaths = tests` and `addopts = -v`.

- `tests/ui/` (25 tests, `[chromium]`): `test_login.py` (12), `test_dashboard.py` (7), `test_user_management.py` (6)
- `tests/api/` (33 tests): `test_authentication_api.py` (7), `test_user_api.py` (13), `test_employee_api.py` (13)
- `tests/e2e/` (9 tests, `[chromium]`): `test_user_workflow.py` (5), `test_employee_workflow.py` (4)
- `tests/unit/` (offline unit tests): `test_agents.py` (LangChain agents, LangGraph workflow, fallback, restricted tools)

## Commands

```powershell
pytest tests/unit -v
pytest tests/ui
pytest tests/api
pytest tests/e2e
pytest tests/ui/test_login.py::TestLogin::test_valid_login
```

UI and E2E tests require network reachability to OrangeHRM (`Settings.BASE_URL`); API tests require network reachability to ReqRes (`https://reqres.in/api`).

## Fixtures & Test Standards

- **Active fixtures (from root `conftest.py`)**:
  - `playwright` (session) — overrides `pytest-playwright` session fixture
  - `browser` (function) — launches `Settings.BROWSER` with `Settings.HEADLESS`
  - `page` (function) — isolated `browser.new_context()` with `Settings.TIMEOUT`
  - `api_request_context` (function) — `playwright.request.new_context(base_url=Settings.API_BASE_URL)`
- **Note**: Fixtures inside `fixtures/` (`sample_employee`, `auth_token`, `test_user`, `headless_browser`) are not loaded by `conftest.py`.
- Follow Arrange-Act-Assert, `test_*.py` filenames, `Test*` classes, `test_*` methods, POM classes for UI/E2E, API clients for API tests, and `utils.assertions.Assertions`.
- Keep tests order-independent; use `DataFactory` (`data/data_factory.py`) for generated payloads.

## Known Quirks in Existing Tests

- **Hard-coded API base URL**: `tests/api/*.py` instantiate `BaseClient(api_request_context, "https://reqres.in/api")` or `AuthClient(...)` with a literal URL instead of `Settings.API_BASE_URL`.
- **`Constants` vs. `Settings`**: `tests/ui/` and `tests/e2e/` pull credentials and URL fragments from `config.constants.Constants`, while `pages/` read `Settings`.
- **Direct `.page` access**: Some UI/E2E tests inspect `login_page.page` or `user_page.page` directly instead of wrapping checks in POM methods.
- **Incomplete assertions/inputs in sample flows**: `test_user_management.py::test_create_user_with_random_data` and `test_employee_workflow.py::test_login_and_create_employee_flow` pass `""` for `employee_name` and have no post-save assertion; `test_employee_workflow.py::test_employee_update_flow` checks `user_page.save_button` without clicking `Add` first.
