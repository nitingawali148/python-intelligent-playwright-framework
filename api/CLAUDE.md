# api/CLAUDE.md

Guidance for the REST API automation layer (`api/clients/`, `api/endpoints/`, `api/schemas/`).

## Files

- `clients/base_client.py` — `BaseClient(request_context: APIRequestContext, base_url: str)` providing `get`, `post`, `put`, `patch`, `delete`
- `clients/auth_client.py` — `AuthClient(BaseClient)` providing `login(username, password)`
- `endpoints/user_endpoints.py` — `UserEndpoints` (`LOGIN`, `REGISTER`, `USERS`, `CREATE_USER`, `USER_BY_ID`) and a duplicate `EmployeeEndpoints`
- `endpoints/employee_endpoints.py` — `EmployeeEndpoints` (`EMPLOYEES`, `CREATE_EMPLOYEE`, `EMPLOYEE_BY_ID`)
- `schemas/user_schema.py` — `USER_SCHEMA`, `USER_LIST_SCHEMA`, `LOGIN_SUCCESS_SCHEMA`
- `schemas/employee_schema.py` — `EMPLOYEE_SCHEMA`, `EMPLOYEE_LIST_SCHEMA`

## Conventions

- Keep HTTP transport in `api/clients/`, route paths in `api/endpoints/`, and response shape definitions in `api/schemas/`.
- All clients accept Playwright's `APIRequestContext` (supplied by the `api_request_context` fixture in root `conftest.py`) and pass `data=` as JSON payloads.
- Do not hard-code secrets or auth tokens in clients or endpoint definitions.

## Known Quirks

- **Duplicate `EmployeeEndpoints` definition**: `EmployeeEndpoints` is defined in both `api/endpoints/user_endpoints.py` (without `CREATE_EMPLOYEE`) and `api/endpoints/employee_endpoints.py` (with `CREATE_EMPLOYEE`). Always import `EmployeeEndpoints` from `api.endpoints.employee_endpoints`.
- **Schema validation**: `jsonschema` is not in `requirements.txt`. Schema dicts follow JSON Schema structure, and API tests currently verify required fields manually by iterating `SCHEMA.get("required", [])`.
- **`AuthClient.login()` payload key**: `AuthClient.login(username, password)` posts `{"username": username, "password": password}` to `"/login"`. ReqRes `/login` expects `"email"` (existing auth tests either pass an email address into `username` or call `client.post(UserEndpoints.LOGIN, data={"email": ...})`).
