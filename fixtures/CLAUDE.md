# fixtures/CLAUDE.md

Guidance for supplementary pytest fixture modules in `fixtures/`.

## Files

- `api_fixture.py` — `sample_employee`: returns `{"first_name": "John", "last_name": "Doe", "employee_id": "EMP001"}`
- `auth_fixture.py` — `auth_token` (returns `"fake-token-123"`), `test_user` (returns `{"username": "Admin", "password": "admin123"}`)
- `browser_fixture.py` — `headless_browser` (returns static `True`)

## Important Integration Note

- Root `conftest.py` defines the active core fixtures (`playwright`, `browser`, `page`, `api_request_context`) and **does not** import these modules or register `pytest_plugins`.
- Pytest does **not** automatically discover fixtures inside `fixtures/*.py`. To use them in tests, either import the fixture symbols into the test module or expose them in root `conftest.py`.
- `auth_token`, `test_user`, and `headless_browser` currently return static placeholder values rather than reading `config.settings.Settings` or performing a live login call.
