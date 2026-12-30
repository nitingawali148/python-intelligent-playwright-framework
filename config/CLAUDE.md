# config/CLAUDE.md

Guidance for configuration and environment management modules in `config/`.

## Files

- `settings.py` — `Settings` class and `_read_env_file()` helper. Loads `.env` at import time.
- `constants.py` — `Constants` class with fixed OrangeHRM demo credentials (`VALID_USERNAME`, `VALID_PASSWORD`, `INVALID_USERNAME`, `INVALID_PASSWORD`) and URL path fragments.
- `environments.py` — `Environments` class defining `QA`, `STAGING`, and `PRODUCTION` base URL constants.

## Settings Behavior

`config/settings.py` exposes class attributes on `Settings`:

- **Runtime config** (via `os.getenv` after `load_dotenv()`): `BASE_URL`, `BROWSER`, `HEADLESS`, `TIMEOUT`, `API_BASE_URL`, `USERNAME`, `PASSWORD`
- **OrangeHRM URL fragments**: `DASHBOARD_URL_PART`, `LOGIN_URL_PART`, `PIM_URL_PART`, `ADMIN_URL_PART`
- **AI keys** (via `os.getenv(...)` after `load_dotenv()`, with fallback to legacy space-separated keys in `_read_env_file("../.env")`): `GROQ_API_KEY`, `GOOGLE_GEMINI_API_KEY`, `NVIDIA_API_KEY`, `NVIDIA_TEST_API_KEY`
- **LLM overrides** (optional): `LLM_PROVIDER` (`groq`, `gemini`, `nvidia`), `LLM_MODEL`, `LLM_TEMPERATURE` (default `0.0`)
- `Settings.has_ai_keys()` returns `True` if any AI key attribute is truthy.

## Rules & Gotchas

- **Standard `.env` format**: Use `UPPER_SNAKE_CASE` keys without spaces in `.env` and `.env.example` (`GROQ_API_KEY`, `GOOGLE_GEMINI_API_KEY`, `NVIDIA_API_KEY`, `NVIDIA_TEST_API_KEY`). `_read_env_file()` remains as a backwards-compatible fallback for legacy space-separated keys.
- **Windows `USERNAME` precedence**: Because `load_dotenv()` runs without `override=True`, Windows's built-in `%USERNAME%` env var overrides `.env`'s `USERNAME` unless explicitly overridden (UI tests currently use `Constants.VALID_USERNAME` instead).
- **Duplicated URL fragments**: `DASHBOARD_URL_PART`, `LOGIN_URL_PART`, `PIM_URL_PART`, and `ADMIN_URL_PART` exist on both `Settings` (used by `pages/`) and `Constants` (used by `tests/`). Keep both aligned when changing paths.
- **Standalone `Environments`**: `Environments` is not wired into `Settings` or `conftest.py`.
- **Secrets**: Never read, print, or commit `.env` values. Document any newly added variables in `.env.example`.
