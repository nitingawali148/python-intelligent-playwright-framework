"""
config/environments.py

Environment-specific base URL constants.

Purpose:
- Define named URLs for QA, Staging, and Production environments.
- Allow tests or fixtures to select an environment by name.

Reason:
- Separating environment URLs from test logic makes it easy to
  switch targets without editing test code.

Execution:
- Import this class and reference attributes, e.g.
  Environments.QA or Environments.STAGING.

Integration:
- Referenced by configuration and fixtures that need environment
  awareness. Currently settings.py uses BASE_URL from .env instead,
  but this module is available for future environment switching.
"""


class Environments:
    """
    Named environment URLs.

    Attributes:
        QA: URL for the QA environment.
        STAGING: URL for the Staging environment.
        PRODUCTION: URL for the Production environment.
    """

    # QA environment target (OrangeHRM demo used as placeholder).
    QA = "https://opensource-demo.orangehrmlive.com"

    # Staging environment target.
    STAGING = "https://opensource-demo.orangehrmlive.com"

    # Production-safe read-only checks target.
    PRODUCTION = "https://opensource-demo.orangehrmlive.com"
