"""
data/data_factory.py

Factory for building test data objects using the DataGenerator.

Purpose:
- Provide a thin layer that constructs user and employee dictionaries
  from random generators.
- Centralise data creation so tests do not call DataGenerator directly
  in multiple places.

Reason:
- Factories make it easy to change data shape in one location.
- Tests remain readable: DataFactory.build_user() expresses intent.

Execution:
- Import DataFactory and call static methods to obtain test payloads.

Integration:
- Used by UI tests (user creation) and API tests (payload bodies).
"""

from utils.data_generator import DataGenerator


class DataFactory:
    """
    Factory class for creating test data fixtures.

    Methods:
        build_user: Return a randomly generated user dictionary.
        build_employee: Return a randomly generated employee dictionary.
    """

    @staticmethod
    def build_user():
        """
        Build a random user payload.

        Returns:
            dict: A user with username, email, and password.

        Execution:
            - Delegates to DataGenerator.random_user().
        """
        return DataGenerator.random_user()

    @staticmethod
    def build_employee():
        """
        Build a random employee payload.

        Returns:
            dict: An employee with first_name, last_name, employee_id.

        Execution:
            - Delegates to DataGenerator.random_employee().
        """
        return DataGenerator.random_employee()
