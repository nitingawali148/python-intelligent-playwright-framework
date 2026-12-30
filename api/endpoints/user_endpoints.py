"""
api/endpoints/user_endpoints.py

API endpoint path constants for user-related resources.

Purpose:
- Centralise URL paths so endpoint strings are not duplicated across
  API clients and tests.

Reason:
- If an API path changes, only this file needs updating.
- Improves readability: UserEndpoints.LOGIN is self-documenting.

Execution:
- Import and reference attributes, e.g. UserEndpoints.USERS.

Integration:
- Used by API clients and tests in tests/api/.
"""


class UserEndpoints:
    """
    Constants for user API endpoint paths.

    Attributes:
        LOGIN: Path for user authentication.
        REGISTER: Path for user registration.
        USERS: Path for the users collection (also used for creation).
        CREATE_USER: Alias for USERS, used when creating a new user.
        USER_BY_ID: Path template for a specific user (contains {id}).
    """

    # Authentication endpoint.
    LOGIN = "/login"

    # Registration endpoint.
    REGISTER = "/register"

    # Collection endpoint for listing and creating users.
    USERS = "/users"

    # Alias for USERS, used explicitly when creating a new user.
    CREATE_USER = "/users"

    # Template for a single user resource; replace {id} with an ID.
    USER_BY_ID = "/users/{id}"


class EmployeeEndpoints:
    """
    Constants for employee API endpoint paths.

    Attributes:
        EMPLOYEES: Path for the employees collection.
        EMPLOYEE_BY_ID: Path template for a specific employee.
    """

    # Collection endpoint for listing and creating employees.
    EMPLOYEES = "/employees"

    # Template for a single employee resource; replace {id} with an ID.
    EMPLOYEE_BY_ID = "/employees/{id}"
