"""
utils/assertions.py

Custom assertion helpers.

Purpose:
- Provide readable, reusable assertion methods with clear failure
  messages.

Reason:
- Plain Python assert statements produce minimal context on failure.
- Helper methods allow consistent phrasing of expected vs actual
  values across the framework.

Execution:
- Call Assertions.assert_equal(actual, expected) or
  Assertions.assert_true(condition) inside tests.

Integration:
- Used heavily by test classes in tests/ui/, tests/api/, and
  tests/e2e/.
"""


class Assertions:
    """
    Static utility class for assertions.

    Methods:
        assert_equal: Verify two values are equal.
        assert_true: Verify a condition is true.
        assert_contains: Verify a substring exists within a text.
    """

    @staticmethod
    def assert_equal(actual, expected, message=""):
        """
        Assert that actual equals expected.

        Args:
            actual: The observed value.
            expected: The value we expected to observe.
            message: Optional custom failure message.

        Execution:
            - If values differ, raises AssertionError with either the
              custom message or a default message showing expected
              vs actual.

        Integration:
            - Used to validate status codes, text content, URLs, etc.
        """
        assert actual == expected, message or f"Expected {expected}, got {actual}"

    @staticmethod
    def assert_true(condition, message=""):
        """
        Assert that a condition is true.

        Args:
            condition: Boolean expression or truthy value.
            message: Optional custom failure message.

        Execution:
            - Raises AssertionError if the condition evaluates to
              False or a falsy value.
        """
        assert condition, message or "Condition is false"

    @staticmethod
    def assert_contains(text, substring, message=""):
        """
        Assert that substring is present within text.

        Args:
            text: The full text to search.
            substring: The fragment expected to be found.
            message: Optional custom failure message.

        Execution:
            - Uses Python's `in` operator to check membership.
            - Raises AssertionError if substring is not found.

        Integration:
            - Used to verify page titles, button text, error messages,
              and response bodies.
        """
        assert substring in text, message or f"'{substring}' not found in '{text}'"
