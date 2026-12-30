"""
api/schemas/user_schema.py

JSON schema definitions for validating user API responses.

Purpose:
- Define expected structure of user objects so tests can validate
  that API responses contain required fields and correct types.

Reason:
- Schema validation catches breaking API changes early.
- Separating schemas from test logic keeps tests readable.

Execution:
- Import schemas and use them with a JSON schema validator library
  (or manual key checks as done in current tests).

Integration:
- Used by tests/api/test_user_api.py for response validation.
"""

# Schema for a single user object returned by the API.
USER_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "email": {"type": "string"},
        "first_name": {"type": "string"},
        "last_name": {"type": "string"},
    },
    # Fields that must be present in every user object.
    "required": ["id", "email"],
}

# Schema for a paginated list of users.
USER_LIST_SCHEMA = {
    "type": "object",
    "properties": {
        "page": {"type": "integer"},
        "per_page": {"type": "integer"},
        "total": {"type": "integer"},
        "data": {"type": "array"},
    },
    "required": ["data"],
}

# Schema for a successful login response containing a token.
LOGIN_SUCCESS_SCHEMA = {
    "type": "object",
    "properties": {
        "token": {"type": "string"},
    },
    "required": ["token"],
}
