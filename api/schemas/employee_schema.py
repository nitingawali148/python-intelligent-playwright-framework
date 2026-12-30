"""
api/schemas/employee_schema.py

JSON schema definitions for validating employee API responses.

Purpose:
- Define expected structure of employee objects for response validation.

Reason:
- Ensures employee API responses contain required fields such as
  first_name and last_name.

Execution:
- Import schemas and use them with a JSON schema validator or manual
  key checks in tests.

Integration:
- Used by tests/api/test_employee_api.py for response validation.
"""

# Schema for a single employee object returned by the API.
EMPLOYEE_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "first_name": {"type": "string"},
        "last_name": {"type": "string"},
        "email": {"type": "string"},
    },
    # Fields that must be present in every employee object.
    "required": ["first_name", "last_name"],
}

# Schema for a paginated list of employees.
EMPLOYEE_LIST_SCHEMA = {
    "type": "object",
    "properties": {
        "data": {"type": "array"},
    },
    "required": ["data"],
}
