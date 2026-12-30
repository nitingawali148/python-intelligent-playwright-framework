"""
utils/data_generator.py

Dynamic test data generation utilities.

Purpose:
- Create random but valid-looking test data (usernames, emails,
  employees) so tests do not depend on static, pre-created records.

Reason:
- Static data can cause collisions when tests run in parallel or
  repeatedly.
- Random data improves test isolation and reduces flakiness caused
  by duplicate records.

Execution:
- Call DataGenerator.random_user() or DataGenerator.random_employee()
  to build payloads for UI or API tests.

Integration:
- Used by data_factory.py and test classes that need fresh data.
"""

import random
import string


class DataGenerator:
    """
    Static utility class for generating random test data.

    Methods:
        random_string: Generate a random lowercase string.
        random_email: Generate a random email address.
        random_user: Generate a random user dictionary.
        random_employee: Generate a random employee dictionary.
    """

    @staticmethod
    def random_string(length=8):
        """
        Generate a random lowercase alphabetic string.

        Args:
            length: Number of characters to generate (default 8).

        Returns:
            str: A random string of lowercase letters.

        Execution:
            - Uses random.choices to sample from ascii_lowercase.
            - Joins the sampled characters into a single string.
        """
        return "".join(random.choices(string.ascii_lowercase, k=length))

    @staticmethod
    def random_email():
        """
        Generate a random email address.

        Returns:
            str: An email of the form user<random>@example.com.

        Execution:
            - Combines a random string with a fixed domain to avoid
              collisions with real users.
        """
        return f"user{DataGenerator.random_string()}@example.com"

    @staticmethod
    def random_user():
        """
        Generate a random user dictionary.

        Returns:
            dict: Keys: username, email, password.

        Execution:
            - Delegates to random_string and random_email to build
              unique credentials for sign-up or user management tests.
        """
        return {
            "username": DataGenerator.random_string(),
            "email": DataGenerator.random_email(),
            "password": "Password123!",
        }

    @staticmethod
    def random_employee():
        """
        Generate a random employee dictionary.

        Returns:
            dict: Keys: first_name, last_name, employee_id.

        Execution:
            - Capitalizes names for realism.
            - Generates an uppercase employee ID.
        """
        return {
            "first_name": DataGenerator.random_string(6).capitalize(),
            "last_name": DataGenerator.random_string(8).capitalize(),
            "employee_id": DataGenerator.random_string(6).upper(),
        }
