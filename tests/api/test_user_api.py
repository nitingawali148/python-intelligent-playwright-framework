"""
tests/api/test_user_api.py

API tests for user CRUD operations using the ReqRes demo API.

Purpose:
- Validate GET (list and single), POST (create), PUT (update),
  PATCH (partial update), DELETE, schema validation, response time,
  and negative scenarios.

Reason:
- User resources are a common API surface; testing all HTTP verbs
  ensures the client and assertions handle each correctly.

Execution:
- Each test uses the api_request_context fixture.
- Requests go through BaseClient (api.clients.base_client).
- Responses validated with utils.assertions.Assertions.
- JSON schemas from api.schemas.user_schema are referenced for field checks.

Pattern:
- Arrange: create BaseClient.
- Act: call the appropriate HTTP verb.
- Assert: verify status, body fields, schema keys, or response time.

Integration:
- Uses api_request_context fixture from conftest.py.
- Uses api.clients.base_client.BaseClient.
- Uses api.endpoints.user_endpoints.UserEndpoints.
- Uses api.schemas.user_schema for schema field names.
"""

from api.clients.base_client import BaseClient
from api.endpoints.user_endpoints import UserEndpoints
from api.schemas.user_schema import USER_SCHEMA, USER_LIST_SCHEMA
from utils.assertions import Assertions


class TestUserAPI:
    """
    Test class covering user API CRUD and validation scenarios.
    """

    def test_get_users_list(self, api_request_context):
        """
        Verify the users list endpoint returns 200 with a data array.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient pointed at reqres.in/api.

        Act:
            - GET /users.

        Assert:
            - Status is 200.
            - Response JSON contains a "data" key.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get(UserEndpoints.USERS)
        Assertions.assert_equal(response.status, 200, "Users list should load")
        body = response.json()
        Assertions.assert_true("data" in body, "Data field missing")

    def test_get_single_user(self, api_request_context):
        """
        Verify fetching a single existing user returns 200.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /users/2.

        Assert:
            - Status is 200.
            - Response JSON contains a "data" key.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get("/users/2")
        Assertions.assert_equal(response.status, 200, "Single user should load")
        body = response.json()
        Assertions.assert_true("data" in body, "User data missing")

    def test_get_user_not_found(self, api_request_context):
        """
        Verify fetching a non-existent user returns 404.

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
        Assertions.assert_equal(response.status, 404, "Missing user should return 404")

    def test_create_user(self, api_request_context):
        """
        Verify creating a user returns a success status.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - POST /users with name and job.

        Assert:
            - Status is 200 or 201.
            - Response JSON contains a "name" field.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.post(
            UserEndpoints.CREATE_USER,
            data={"name": "John", "job": "QA"},
        )
        Assertions.assert_true(response.status in (200, 201), "Create user should succeed")
        body = response.json()
        Assertions.assert_true("name" in body, "Name missing in response")

    def test_update_user(self, api_request_context):
        """
        Verify updating a user via PUT returns a success status.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - PUT /users/2 with updated name and job.

        Assert:
            - Status is 200 or 201.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.put(
            "/users/2",
            data={"name": "Updated", "job": "Lead"},
        )
        Assertions.assert_true(response.status in (200, 201), "Update should succeed")

    def test_patch_user(self, api_request_context):
        """
        Verify partially updating a user via PATCH returns success.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - PATCH /users/2 with a new name.

        Assert:
            - Status is 200 or 201.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.patch(
            "/users/2",
            data={"name": "Patched"},
        )
        Assertions.assert_true(response.status in (200, 201), "Patch should succeed")

    def test_delete_user(self, api_request_context):
        """
        Verify deleting a user returns a success status.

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

    def test_user_schema_has_required_fields(self, api_request_context):
        """
        Verify a single user response contains schema-required fields.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /users/2.

        Assert:
            - Each field listed in USER_SCHEMA["required"] exists in
              the response data object.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get("/users/2")
        body = response.json()
        user_data = body.get("data", {})
        for field in USER_SCHEMA.get("required", []):
            Assertions.assert_true(field in user_data, f"Field {field} missing")

    def test_users_list_is_array(self, api_request_context):
        """
        Verify the users list response data field is an array.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /users.

        Assert:
            - Response JSON "data" value is a Python list.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get(UserEndpoints.USERS)
        body = response.json()
        Assertions.assert_true(isinstance(body.get("data"), list), "Data should be list")

    def test_response_time_acceptable(self, api_request_context):
        """
        Verify the users list responds within 10 seconds.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.
            - Record start time.

        Act:
            - GET /users.
            - Calculate elapsed duration.

        Assert:
            - Duration is less than 10 seconds.
        """
        import time
        client = BaseClient(api_request_context, "https://reqres.in/api")
        start = time.time()
        client.get(UserEndpoints.USERS)
        duration = time.time() - start
        Assertions.assert_true(duration < 10, "Response too slow")

    def test_invalid_user_endpoint(self, api_request_context):
        """
        Verify an invalid user path does not return a server error.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /users/invalid.

        Assert:
            - Status is 400, 404, or 405.
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get("/users/invalid")
        Assertions.assert_true(response.status in (400, 404, 405), "Invalid endpoint")

    def test_user_has_email(self, api_request_context):
        """
        Verify a single user response contains an email field.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create BaseClient.

        Act:
            - GET /users/2.

        Assert:
            - Response data contains "email".
        """
        client = BaseClient(api_request_context, "https://reqres.in/api")
        response = client.get("/users/2")
        body = response.json()
        user_data = body.get("data", {})
        Assertions.assert_true("email" in user_data, "Email missing")

    def test_user_has_first_name(self, api_request_context):
        """
        Verify a single user response contains a first_name field.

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
        user_data = body.get("data", {})
        Assertions.assert_true("first_name" in user_data, "First name missing")
