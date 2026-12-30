"""
api/clients/base_client.py

Base API client for REST API automation.

Purpose:
- Provide reusable HTTP methods (GET, POST, PUT, PATCH, DELETE)
  against a configurable base URL.

Reason:
- Centralising HTTP calls in one class avoids duplicating request
  construction logic across API test modules.
- Playwright's APIRequestContext is used for lightweight, fixture-based
  API testing without external HTTP libraries.

Execution:
- Instantiate with a Playwright APIRequestContext and base URL:
  client = BaseClient(request_context, "https://reqres.in/api")
- Call client.get("/users/2") or client.post("/users", data={...}).

Integration:
- Extended by AuthClient.
- Used by tests/api/* test classes.
"""

from playwright.sync_api import APIRequestContext


class BaseClient:
    """
    Base class for REST API clients.

    Attributes:
        request: Playwright APIRequestContext for making HTTP calls.
        base_url: Base URL prepended to every endpoint.

    Methods:
        get, post, put, patch, delete: Standard HTTP verbs.
    """

    def __init__(self, request_context: APIRequestContext, base_url: str):
        """
        Initialise the BaseClient.

        Args:
            request_context: Playwright APIRequestContext fixture.
            base_url: Root URL for all endpoints (trailing slash optional).

        Execution:
            - Stores the request context and base URL for reuse.
        """
        self.request = request_context
        self.base_url = base_url

    def get(self, endpoint, headers=None):
        """
        Send a GET request to an endpoint.

        Args:
            endpoint: API path appended to base_url.
            headers: Optional dictionary of HTTP headers.

        Returns:
            APIResponse: Playwright response object.

        Execution:
            - Combines base_url and endpoint into the full request URL.
            - Passes optional headers to the request.
        """
        return self.request.get(f"{self.base_url}{endpoint}", headers=headers)

    def post(self, endpoint, data=None, headers=None):
        """
        Send a POST request with optional JSON data.

        Args:
            endpoint: API path appended to base_url.
            data: Optional dictionary payload serialised as JSON.
            headers: Optional dictionary of HTTP headers.

        Returns:
            APIResponse: Playwright response object.

        Execution:
            - Sends the payload as JSON in the request body.
        """
        return self.request.post(f"{self.base_url}{endpoint}", data=data, headers=headers)

    def put(self, endpoint, data=None, headers=None):
        """
        Send a PUT request to replace a resource.

        Args:
            endpoint: API path appended to base_url.
            data: Optional dictionary payload.
            headers: Optional dictionary of HTTP headers.

        Returns:
            APIResponse: Playwright response object.
        """
        return self.request.put(f"{self.base_url}{endpoint}", data=data, headers=headers)

    def patch(self, endpoint, data=None, headers=None):
        """
        Send a PATCH request to partially update a resource.

        Args:
            endpoint: API path appended to base_url.
            data: Optional dictionary payload.
            headers: Optional dictionary of HTTP headers.

        Returns:
            APIResponse: Playwright response object.
        """
        return self.request.patch(f"{self.base_url}{endpoint}", data=data, headers=headers)

    def delete(self, endpoint, headers=None):
        """
        Send a DELETE request to remove a resource.

        Args:
            endpoint: API path appended to base_url.
            headers: Optional dictionary of HTTP headers.

        Returns:
            APIResponse: Playwright response object.
        """
        return self.request.delete(f"{self.base_url}{endpoint}", headers=headers)
