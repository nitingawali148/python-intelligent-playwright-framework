"""
fixtures/auth_fixture.py

Authentication-related pytest fixtures.

Purpose:
- Provide a fake authentication token and a default test user.

Reason:
- Tests that simulate authenticated API calls need a token value.
- A default user avoids duplicating credentials across tests.

Execution:
- Request auth_token or test_user in a test signature.

Integration:
- Used by API and E2E tests that need auth context.
"""

import pytest


@pytest.fixture
def auth_token():
    """
    Provide a placeholder authentication token.

    Returns:
        str: A fake token string ("fake-token-123").

    Execution:
        - Returns a static string; real implementations would obtain
          a token from a login API call.
    """
    return "fake-token-123"


@pytest.fixture
def test_user():
    """
    Provide default test user credentials.

    Returns:
        dict: Username and password for the default test user.

    Execution:
        - Returns credentials matching the OrangeHRM demo defaults.
    """
    return {"username": "Admin", "password": "admin123"}
