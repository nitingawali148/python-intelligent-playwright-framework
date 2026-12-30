"""
config/settings.py

Central configuration module for the framework. Loads environment
variables from a .env file and exposes them as class attributes so
that tests, fixtures, and page objects can read configuration in
one consistent place.

Purpose:
- Load secret and non-secret configuration from .env using python-dotenv.
- Provide default values when environment variables are missing.
- Expose AI/LLM API keys for the AI agent layer.
- Provide a helper to check whether any AI key is configured.

Reason:
- Centralising configuration avoids hard-coding URLs, credentials,
  timeouts, and browser choices inside test logic.
- Using .env keeps secrets out of version control (.gitignore excludes .env).
- Defaults allow the framework to run even if .env is incomplete.

Execution:
- import this module wherever configuration is needed:
  from config.settings import Settings
- Access values as class attributes, e.g. Settings.BASE_URL.

Integration:
- Used by conftest.py (browser, page, api_request_context fixtures).
- Used by page objects (login_page.py, dashboard_page.py, user_page.py).
- Used by API clients (base_client.py, auth_client.py).
- Used by agents to detect whether AI features are enabled.
"""

import os
from dotenv import load_dotenv

# Load standard KEY=VALUE variables from .env into os.environ.
# python-dotenv cannot parse keys that contain spaces (for example
# "Grock Key"), so those AI keys are read manually below.
load_dotenv()


def _read_env_file(path):
    """
    Manually parse a .env file and return a dict of key -> value.

    Reason:
        - python-dotenv skips lines whose key contains a space.
        - This reader splits only on the first "=" so keys like
          "Grock Key" and "NVDIA Test key" are preserved intact.
    """
    env = {}
    if not os.path.exists(path):
        return env
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, _, value = line.partition("=")
            env[key.strip()] = value.strip()
    return env


# Read the raw .env file so space-separated AI key names are captured.
_ENV_FILE = os.path.join(os.path.dirname(__file__), "..", ".env")
_RAW_ENV = _read_env_file(_ENV_FILE)


class Settings:
    """
    Application settings sourced from environment variables.

    Attributes:
        BASE_URL: Target web application URL.
        BROWSER: Playwright browser name (chromium, firefox, webkit).
        HEADLESS: Whether the browser runs without a visible window.
        TIMEOUT: Default Playwright action timeout in milliseconds.
        API_BASE_URL: Base URL for REST API requests.
        USERNAME: Default username for UI login tests.
        PASSWORD: Default password for UI login tests.
        GROQ_API_KEY: Groq LLM API key (GROQ_API_KEY in .env).
        GOOGLE_GEMINI_API_KEY: Google Gemini API key (GOOGLE_GEMINI_API_KEY in .env).
        NVIDIA_API_KEY: NVIDIA API key (NVIDIA_API_KEY in .env).
        NVIDIA_TEST_API_KEY: NVIDIA test API key (NVIDIA_TEST_API_KEY in .env).
        LLM_PROVIDER: Optional explicit LLM provider (groq, gemini, nvidia).
        LLM_MODEL: Optional explicit LLM model identifier.
        LLM_TEMPERATURE: Sampling temperature for LLM agents (default 0.0).
    """

    # Web application target URL. Defaults to OrangeHRM demo if not set.
    BASE_URL = os.getenv("BASE_URL", "https://opensource-demo.orangehrmlive.com")

    # Browser engine for UI tests. Defaults to Chromium.
    BROWSER = os.getenv("BROWSER", "chromium")

    # Headless mode flag. Converts the string "true"/"false" to a boolean.
    HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

    # Default timeout for Playwright actions, in milliseconds.
    TIMEOUT = int(os.getenv("TIMEOUT", "30000"))

    # Base URL for REST API examples (ReqRes public demo API).
    API_BASE_URL = os.getenv("API_BASE_URL", "https://reqres.in/api")

    # Default credentials for OrangeHRM demo login.
    USERNAME = os.getenv("USERNAME", "Admin")
    PASSWORD = os.getenv("PASSWORD", "admin123")

    # OrangeHRM demo URL path fragments.
    DASHBOARD_URL_PART = "/web/index.php/dashboard/index"
    LOGIN_URL_PART = "/web/index.php/auth/login"
    PIM_URL_PART = "/web/index.php/pim/viewEmployeeList"
    ADMIN_URL_PART = "/web/index.php/admin/viewSystemUsers"

    # ------------------------------------------------------------------
    # AI / LLM API keys. Read from .env via python-dotenv, with fallback
    # to legacy space-separated key names so agents degrade gracefully
    # when no LLM credentials are provided.
    # ------------------------------------------------------------------
    GROQ_API_KEY = (
        os.getenv("GROQ_API_KEY")
        or _RAW_ENV.get("Groq Key")
        or _RAW_ENV.get("Grock Key", "")
    )
    GOOGLE_GEMINI_API_KEY = (
        os.getenv("GOOGLE_GEMINI_API_KEY")
        or _RAW_ENV.get("Google gemoni key", "")
    )
    NVIDIA_API_KEY = (
        os.getenv("NVIDIA_API_KEY")
        or _RAW_ENV.get("NVDIA Key", "")
    )
    NVIDIA_TEST_API_KEY = (
        os.getenv("NVIDIA_TEST_API_KEY")
        or _RAW_ENV.get("NVDIA Test key", "")
    )
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "").strip().lower()
    LLM_MODEL = os.getenv("LLM_MODEL", "").strip()
    LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0"))

    @classmethod
    def has_ai_keys(cls):
        """
        Check whether at least one AI/LLM API key is configured.

        Returns:
            bool: True if any AI key is present, False otherwise.

        Reason:
            - Allows AI agent features to degrade gracefully when no
              LLM credentials are provided.
        """
        return bool(
            cls.GROQ_API_KEY
            or cls.GOOGLE_GEMINI_API_KEY
            or cls.NVIDIA_API_KEY
            or cls.NVIDIA_TEST_API_KEY
        )
