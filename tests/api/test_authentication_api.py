"""
tests/api/test_authentication_api.py

API tests for authentication endpoints using the ReqRes demo API.

Purpose:
- Validate login success, invalid credentials, registration, and
  missing-payload handling.

Reason:
- Authentication gates access to protected API resources; its behavior
  must be verified for both positive and negative cases.

Execution:
- Each test uses the api_request_context fixture from conftest.py.
- Requests are made through AuthClient (api.clients.auth_client).
- Responses are validated with utils.assertions.Assertions.

Pattern:
- Arrange: create AuthClient with the API request context.
- Act: call client.login() or client.post().
- Assert: verify status codes and response body fields.

Integration:
- Uses api_request_context fixture from conftest.py.
- Uses api.clients.auth_client.AuthClient.
- Uses api.endpoints.user_endpoints.UserEndpoints for paths.
"""

from api.clients.auth_client import AuthClient
from api.endpoints.user_endpoints import UserEndpoints
from utils.assertions import Assertions


class TestAuthenticationAPI:
    """
    Test class covering authentication API scenarios.
    """

    def test_login_success(self, api_request_context):
        """
        Verify valid credentials return a 200 and a token.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create AuthClient pointed at reqres.in/api.

        Act:
            - Call login with ReqRes test credentials.

        Assert:
            - Status is 200.
            - Response JSON contains a token field.
        """
        client = AuthClient(api_request_context, "https://reqres.in/api")
        response = client.login("eve.holt@reqres.in", "cityslicka")
        Assertions.assert_equal(response.status, 200, "Login should succeed")
        body = response.json()
        Assertions.assert_contains(body.get("token", ""), "token", "Token missing")

    def test_login_invalid_credentials(self, api_request_context):
        """
        Verify invalid credentials return a 400 error.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create AuthClient.

        Act:
            - Call login with wrong email and password.

        Assert:
            - Status is 400 (client error).
        """
        client = AuthClient(api_request_context, "https://reqres.in/api")
        response = client.login("wrong@email.com", "wrongpass")
        Assertions.assert_equal(response.status, 400, "Invalid login should fail")

    def test_login_endpoint_exists(self, api_request_context):
        """
        Verify the login endpoint responds (not a 5xx server error).

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create AuthClient.

        Act:
            - Send a GET to the login path.

        Assert:
            - Status is 200, 404, or 405 (not a server failure).
        """
        client = AuthClient(api_request_context, "https://reqres.in/api")
        response = client.get(UserEndpoints.LOGIN)
        Assertions.assert_true(response.status in (200, 404, 405), "Unexpected status")

    def test_register_user(self, api_request_context):
        """
        Verify user registration returns a success status.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create AuthClient.

        Act:
            - POST to /register with email and password.

        Assert:
            - Status is 200 or 201.
        """
        client = AuthClient(api_request_context, "https://reqres.in/api")
        response = client.post(
            UserEndpoints.REGISTER,
            data={"email": "eve.holt@reqres.in", "password": "pistol"},
        )
        Assertions.assert_true(response.status in (200, 201), "Register should succeed")

    def test_login_response_has_token(self, api_request_context):
        """
        Verify a successful login response includes a token field.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create AuthClient.

        Act:
            - Call login with valid credentials.

        Assert:
            - The response JSON body contains the key "token".
        """
        client = AuthClient(api_request_context, "https://reqres.in/api")
        response = client.login("eve.holt@reqres.in", "cityslicka")
        body = response.json()
        Assertions.assert_true("token" in body, "Token missing in response")

    def test_login_missing_password(self, api_request_context):
        """
        Verify login without a password returns 400.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create AuthClient.

        Act:
            - POST to /login with email only.

        Assert:
            - Status is 400.
        """
        client = AuthClient(api_request_context, "https://reqres.in/api")
        response = client.post(
            UserEndpoints.LOGIN,
            data={"email": "eve.holt@reqres.in"},
        )
        Assertions.assert_equal(response.status, 400, "Missing password should fail")

    def test_login_missing_email(self, api_request_context):
        """
        Verify login without an email returns 400.

        Args:
            api_request_context: Playwright APIRequestContext fixture.

        Arrange:
            - Create AuthClient.

        Act:
            - POST to /login with password only.

        Assert:
            - Status is 400.
        """
        client = AuthClient(api_request_context, "https://reqres.in/api")
        response = client.post(
            UserEndpoints.LOGIN,
            data={"password": "cityslicka"},
        )
        Assertions.assert_equal(response.status, 400, "Missing email should fail")
