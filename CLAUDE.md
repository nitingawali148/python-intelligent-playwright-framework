# CLAUDE.md

This file provides guidance to Claude Code when working in this repository.

## Project Overview

Python-based Playwright + Pytest test automation framework built around the Page Object Model (POM) and Arrange-Act-Assert pattern.

- **UI / E2E target**: OrangeHRM demo (`https://opensource-demo.orangehrmlive.com`)
- **API target**: ReqRes public demo API (`https://reqres.in/api`)
- **AI / MCP layer**: LangChain + LangGraph agent implementations (`agents/`) backed by versioned prompt templates (`prompts/`) and restricted read-only workspace tools (`mcp/`). Conventional UI, API, and E2E tests run without LLM keys or live AI calls.

## Environment & Common Commands

### Setup (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
```

On macOS/Linux, activate with `source venv/bin/activate` and copy with `cp .env.example .env`. If a local `venv/` already exists, prefer `.\venv\Scripts\python.exe`.

### Test Execution

`pytest.ini` configures `testpaths = tests` and `addopts = -v`.

```powershell
pytest --collect-only -q          # Offline collection check (tests across UI/API/E2E/unit)
pytest tests/unit -v              # Offline unit tests for LangChain agents & tools
pytest -v                         # Run full suite (requires network to OrangeHRM & ReqRes)
pytest tests/ui                   # UI tests only (25 tests)
pytest tests/api                  # API tests only (33 tests)
pytest tests/e2e                  # End-to-end tests only (9 tests)
pytest tests/ui/test_login.py     # Single test module
pytest --headed                   # Run with visible browser
python run_agents.py              # Execute AI agent stub smoke demo
```

### Installed Dependencies (`requirements.txt`)

- `playwright`, `pytest`, `pytest-playwright`, `python-dotenv`, `langchain`, `langchain-core`, `langchain-groq`, `langchain-google-genai`, `langchain-nvidia-ai-endpoints`
- **Not installed**: `pytest-html`, `allure-pytest`, `jsonschema`, and the `mcp` Python SDK are not in `requirements.txt` or `venv/`. Do not import them unless added to `requirements.txt` and installed.

## Architecture & Scoped CLAUDE.md Map

Keep UI (`pages/`), API (`api/`), and AI (`agents/`, `mcp/`, `prompts/`) layers decoupled. Module-specific guidance lives in:

- [config/CLAUDE.md](config/CLAUDE.md) — `Settings` (`.env` loader via `python-dotenv` + legacy fallback), `Constants`, `Environments`
- [pages/CLAUDE.md](pages/CLAUDE.md) — Page Object Model (`LoginPage`, `DashboardPage`, `UserPage`) and `pages/components/` (`Header`, `Sidebar`, `Modal`, `DataTable`)
- [api/CLAUDE.md](api/CLAUDE.md) — `BaseClient`, `AuthClient`, `UserEndpoints`, `EmployeeEndpoints`, JSON schema dicts
- [tests/CLAUDE.md](tests/CLAUDE.md) — `tests/ui/`, `tests/api/`, `tests/e2e/`, root `conftest.py` fixtures
- [fixtures/CLAUDE.md](fixtures/CLAUDE.md) — Additional fixture modules (`api_fixture.py`, `auth_fixture.py`, `browser_fixture.py`)
- [data/CLAUDE.md](data/CLAUDE.md) — `DataFactory` and static JSON data files
- [utils/CLAUDE.md](utils/CLAUDE.md) — `Assertions`, `DataGenerator`, `get_logger`, `Screenshot`, `Waits`
- [agents/CLAUDE.md](agents/CLAUDE.md) — `PlannerAgent`, `GeneratorAgent`, `FailureAnalyzerAgent`, `HealerAgent` stubs
- [mcp/CLAUDE.md](mcp/CLAUDE.md) — `BrowserServer`, `FilesystemServer`, `ToolRegistry` interface stubs
- [prompts/CLAUDE.md](prompts/CLAUDE.md) — Versioned `v1`–`v4` prompts and `prompts/templates/`

Other key files:

- `conftest.py` — Active pytest fixtures (`playwright`, `browser`, `page`, `api_request_context`)
- `reports/` — Output folders (`html/`, `logs/`, `screenshots/`, `traces/`, `videos/`)
- `.github/copilot-instructions.md` — Coding, POM, pytest, and AI-review rules
- `.github/workflows/playwright-tests.yml` — CI pipeline (Python `3.11` on `ubuntu-latest`, runs on push/PR to `main` and daily cron `0 2 * * *`, installs deps + `playwright install --with-deps`, runs `pytest -v`, uploads `reports/`)

## Mandatory Engineering & Safety Rules

- **Python only**: Do not generate TypeScript, JavaScript, or Node.js implementation files.
- **Naming & style**: Follow `.github/copilot-instructions.md` — `snake_case` for functions/variables/modules, `PascalCase` for classes, `test_*.py` for test files, `*_page.py` for page objects, type hints where appropriate, and docstrings on all functions and classes.
- **Secrets**: Never read, print, log, or commit `.env` values. Use `.env.example` as the template and `utils.logger.get_logger(__name__)` without logging credentials.
- **AI safety gates**: Never auto-apply AI-generated tests or self-healing locator patches without engineer review (`GeneratorAgent` and `HealerAgent` enforce `requires_approval=True`). Keep offline fallback intact when AI keys or services are unavailable.
- **Verification honesty**: Never claim tests passed unless actually executed; `pytest --collect-only -q` works offline, while running `tests/ui`, `tests/e2e`, and `tests/api` requires reachable OrangeHRM/ReqRes endpoints.

## Known Codebase Quirks & Documentation Discrepancies

- **Legacy `.env` key compatibility**: Standard `.env` keys use `UPPER_SNAKE_CASE` (`GROQ_API_KEY`, `GOOGLE_GEMINI_API_KEY`, `NVIDIA_API_KEY`, `NVIDIA_TEST_API_KEY`). `config/settings.py` also keeps fallback support via `_read_env_file()` for legacy space-separated key names (`"Groq Key"`, `"Grock Key"`, `"Google gemoni key"`, `"NVDIA Key"`, `"NVDIA Test key"`). Note: on Windows, OS `%USERNAME%` takes precedence over `.env`'s `USERNAME` when `load_dotenv()` runs without `override=True`.
- **Unregistered `fixtures/`**: Modules under `fixtures/` are not imported or listed in `pytest_plugins` in `conftest.py`.
- **JSON files with comments**: `data/test_data.json` and `data/users.json` contain `//` comments and will fail standard `json.load()` unless cleaned.
- **`.gitignore` reports path**: `.gitignore` ignores `.reports/` (with a leading dot), whereas the repository's artifact directory is `reports/`.
- **Aspirational docs vs. actual code**: `prompt.md`, `Python_Playwright_Intelligent_QA_Framework.html`, `Multi_Agent_RAG_SDD_QA_Framework.html`, and `command.md` describe planned/reference architectures (e.g., LangChain/LangGraph, Allure, `pytest-html`, 9 test modules, `python-playwright-intelligent-framework` folder name). Rely on the actual Python files and `pytest --collect-only -q` output as the source of truth.
