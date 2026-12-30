"""
api/endpoints/employee_endpoints.py

API endpoint path constants for employee-related resources.

Purpose:
- Centralise employee API path strings.

Reason:
- Keeps endpoint definitions in one place for maintainability.

Execution:
- Import and reference attributes, e.g. EmployeeEndpoints.EMPLOYEES.

Integration:
- Used by API tests and clients dealing with employee resources.
"""


class EmployeeEndpoints:
    """
    Constants for employee API endpoint paths.

    Attributes:
        EMPLOYEES: Path for the employees collection (also used for creation).
        CREATE_EMPLOYEE: Alias for EMPLOYEES, used when creating a new employee.
        EMPLOYEE_BY_ID: Path template for a specific employee.
    """

    # Collection endpoint for listing and creating employees.
    EMPLOYEES = "/employees"

    # Alias for EMPLOYEES, used explicitly when creating a new employee.
    CREATE_EMPLOYEE = "/employees"

    # Template for a single employee resource; replace {id} with an ID.
    EMPLOYEE_BY_ID = "/employees/{id}"
