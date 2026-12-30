# data/CLAUDE.md

Guidance for test data factories and static test data files in `data/`.

## Files

- `data_factory.py` — `DataFactory` with static methods `build_user()` and `build_employee()`, delegating to `utils.data_generator.DataGenerator`.
- `test_data.json` — Placeholder `TEST_USER`, `INVALID_USER`, and `NEW_EMPLOYEE` records.
- `users.json` — Placeholder `valid` and `invalid` login credentials.

## Rules & Gotchas

- **Comments inside `.json` files**: Both `test_data.json` and `users.json` contain `//` single-line comments, which are invalid in standard RFC 8259 JSON and cause `json.load()` to raise `JSONDecodeError`. Currently no test loads these files; if you add a loader, strip `//` comments or remove comments from the `.json` files.
- **Prefer dynamic data**: Use `DataFactory.build_user()` / `DataFactory.build_employee()` for tests that create records so parallel or repeated runs avoid collisions.
- **No real secrets**: Keep only safe demo placeholders in `data/`; real credentials belong in `.env`.
