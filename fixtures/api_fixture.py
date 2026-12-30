"""
fixtures/api_fixture.py

Additional API-related pytest fixtures.

Purpose:
- Provide a sample employee dictionary for API tests.

Reason:
- Tests that create or update employees need a consistent payload
  shape without duplicating the dictionary in every test.

Execution:
- Request sample_employee in an API test signature.

Integration:
- Used by API test classes as a ready-made payload.
"""

import pytest


@pytest.fixture
def sample_employee():
    """
    Provide a sample employee payload.

    Returns:
        dict: Employee data with first_name, last_name, employee_id.

    Execution:
        - Returns a static dictionary usable as POST/PUT body.
    """
    return {"first_name": "John", "last_name": "Doe", "employee_id": "EMP001"}
