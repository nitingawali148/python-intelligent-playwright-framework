"""
api/clients/auth_client.py

Authentication API client extending BaseClient.

Purpose:
- Provide login-specific API operations.

Reason:
- Authentication is a common prerequisite for API tests; isolating it
  in a dedicated client keeps auth logic separate from generic CRUD.

Execution:
- Instantiate with an APIRequestContext and base URL.
- Call client.login(username, password) to authenticate.

Integration:
- Used by tests/api/test_authentication_api.py.
"""

from api.clients.base_client import BaseClient


class AuthClient(BaseClient):
    """
    Client for authentication-related API endpoints.

    Inherits:
        BaseClient: Provides get, post, put, patch, delete methods.

    Methods:
        login: Submit credentials to the login endpoint.
    """

    def __init__(self, request_context, base_url):
        """
        Initialise the AuthClient.

        Args:
            request_context: Playwright APIRequestContext fixture.
            base_url: Base URL for the API.

        Execution:
            - Delegates to BaseClient.__init__ to store context and URL.
        """
        super().__init__(request_context, base_url)

    def login(self, username, password):
        """
        Authenticate a user via the login endpoint.

        Args:
            username: User identifier.
            password: User password.

        Returns:
            APIResponse: Playwright response object from the login call.

        Execution:
            - Sends a POST to the /login endpoint with username and
              password as JSON form data.
            - Returns the response so the caller can inspect status
              and extract a token if present.
        """
        return self.post("/login", data={"username": username, "password": password})
