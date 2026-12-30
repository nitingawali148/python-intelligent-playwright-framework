"""
tests/api/test_employee_api.py

API tests for employee CRUD operations using the ReqRes demo API.

Purpose:
- Validate GET (list and single), POST (create), PUT (update),
  DELETE, schema validation, response time, and negative scenarios
  for employee resources.

Reason:
- Employee resources mirror user resources; testing them separately
  demonstrates the framework can handle multiple API domains.

Execution:
- Each test uses the api_request_context fixture.
- Requests go through BaseClient.
- Responses validated with utils.assertions.Assertions.
- JSON schemas from api.schemas.employee_schema are referenced.

Pattern:
- Arrange: create BaseClient.
- Act: call HTTP verb.
- Assert: verify status, body fields, schema keys, response time.

Integration:
- Uses api_request_context fixture from conftest.py.
- Uses api.clients.base_client.BaseClient.
- Uses api.endpoints.employee_endpoints.EmployeeEndpoints.
- Uses api.schemas.employee_schema for schema field names.
"""

from api.clients.base_client import BaseClient
from api.endpoints.employee_endpoints import EmployeeEndpoints
from api.schemas.employee_schema import EMPLOYEE_SCHEMA, EMPLOYEE_LIST_SCHEMA
from utils.assertions import Assertions


class TestEmployeeAPI:
    """
    Test class covering employee API CRUD and validation scenarios.
    """

    def test_get_employees_list(self, api_request_context):
        """
        Verify the employees list endpoint returns 200 with data.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient pointed at reqres.in/api.

        Act:
            - GET /employees.

        Assert:
            - Status is 200.
            - Response JSON contains a "data" key.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get(EmployeeEndpoints.EMPLOYEES)
        Assertions.assert_equal(response.status, 200, "Employees list should load")
        body = response.json()
        Assertions.assert_true("data" in body, "Data field missing")

    def test_get_single_employee(self, api_request_context):
        """
        Verify fetching a single existing employee returns 200.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /users/2 (ReqRes uses /users for person records).

        Assert:
            - Status is 200.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get("/users/2")
        Assertions.assert_equal(response.status, 200, "Single employee should load")

    def test_get_employee_not_found(self, api_request_context):
        """
        Verify fetching a non-existent employee returns 404.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /users/99999.

        Assert:
            - Status is 404.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get("/users/99999")
        Assertions.assert_equal(response.status, 404, "Missing employee should return 404")

    def test_create_employee(self, api_request_context):
        """
        Verify creating an employee returns a success status.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - POST /employees with first_name and last_name.

        Assert:
            - Status is 200 or 201.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.post(
            EmployeeEndpoints.CREATE_EMPLOYEE,
            data={"first_name": "Jane", "last_name": "Doe"},
        )
        Assertions.assert_true(response.status in (200, 201), "Create employee should succeed")

    def test_create_employee_missing_name(self, api_request_context):
        """
        Verify creating an employee with an empty payload is handled.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - POST /employees with an empty dictionary.

        Assert:
            - Status is 200, 201, or 400 (framework handles gracefully).
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.post(
            EmployeeEndpoints.CREATE_EMPLOYEE,
            data={},
        )
        Assertions.assert_true(response.status in (200, 201, 400), "Should handle empty payload")

    def test_update_employee(self, api_request_context):
        """
        Verify updating an employee via PUT returns success.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - PUT /users/2 with updated names.

        Assert:
            - Status is 200 or 201.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.put(
            "/users/2",
            data={"first_name": "Updated", "last_name": "Name"},
        )
        Assertions.assert_true(response.status in (200, 201), "Update should succeed")

    def test_delete_employee(self, api_request_context):
        """
        Verify deleting an employee returns a success status.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - DELETE /users/2.

        Assert:
            - Status is 200 or 204.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.delete("/users/2")
        Assertions.assert_true(response.status in (200, 204), "Delete should succeed")

    def test_employee_schema_required_fields(self, api_request_context):
        """
        Verify an employee response contains schema-required fields.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /users/2.

        Assert:
            - Each field in EMPLOYEE_SCHEMA["required"] exists in
              the response data object.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get("/users/2")
        body = response.json()
        data = body.get("data", {})
        for field in EMPLOYEE_SCHEMA.get("required", []):
            Assertions.assert_true(field in data, f"Field {field} missing")

    def test_employee_list_data_is_array(self, api_request_context):
        """
        Verify the employees list response data field is an array.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /employees.

        Assert:
            - Response JSON "data" value is a Python list.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get(EmployeeEndpoints.EMPLOYEES)
        body = response.json()
        Assertions.assert_true(isinstance(body.get("data"), list), "Data should be list")

    def test_employee_response_time(self, api_request_context):
        """
        Verify the employees list responds within 10 seconds.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.
            - Record start time.

        Act:
            - GET /employees.
            - Calculate elapsed duration.

        Assert:
            - Duration is less than 10 seconds.
        """
        import time
        client = BaseClient(api_request_context, "https://reqres.in/api")
        start = time.time()
        client.get(EmployeeEndpoints.EMPLOYEES)
        duration = time.time() - start
        Assertions.assert_true(duration < 10, "Response too slow")

    def test_employee_has_first_name(self, api_request_context):
        """
        Verify an employee response contains first_name.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /users/2.

        Assert:
            - Response data contains "first_name".
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get("/users/2")
        body = response.json()
        data = body.get("data", {})
        Assertions.assert_true("first_name" in data, "First name missing")

    def test_employee_has_last_name(self, api_request_context):
        """
        Verify an employee response contains last_name.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /users/2.

        Assert:
            - Response data contains "last_name".
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get("/users/2")
        body = response.json()
        data = body.get("data", {})
        Assertions.assert_true("last_name" in data, "Last name missing")

    def test_invalid_employee_endpoint(self, api_request_context):
        """
        Verify an invalid employee path does not return a server error.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /employees/invalid.

        Assert:
            - Status is 400, 404, or 405.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get("/employees/invalid")
        Assertions.assert_true(response.status in (400, 404, 405), "Invalid endpoint")
