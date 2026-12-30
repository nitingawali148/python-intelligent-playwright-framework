# Python Playwright Intelligent Framework

A beginner-friendly test automation framework using Python, Playwright, and Pytest. Follows the Page Object Model (POM) and Arrange-Act-Assert pattern. Targets the OrangeHRM demo application for UI tests and ReqRes for API examples.

## Folder Structure

```
python-playwright-intelligent-framework/
├── tests/
│   ├── ui/              # UI tests (login, dashboard, user management)
│   ├── api/             # API tests (authentication, user, employee)
│   └── e2e/             # End-to-end workflow tests
├── pages/
│   ├── login_page.py
│   ├── dashboard_page.py
│   ├── user_page.py
│   └── components/      # Reusable UI components (header, sidebar, modal, data_table)
├── api/
│   ├── clients/         # base_client.py, auth_client.py
│   ├── endpoints/       # user_endpoints.py, employee_endpoints.py
│   └── schemas/         # user_schema.py, employee_schema.py
├── fixtures/
│   ├── browser_fixture.py
│   ├── api_fixture.py
│   └── auth_fixture.py
├── utils/
│   ├── logger.py
│   ├── waits.py
│   ├── screenshot.py
│   ├── assertions.py
│   └── data_generator.py
├── data/
│   ├── test_data.json
│   ├── users.json
│   └── data_factory.py
├── config/
│   ├── settings.py      # Loads .env via python-dotenv
│   ├── environments.py
│   └── constants.py
├── prompts/             # Versioned AI prompt templates (v1-v4 + templates)
├── agents/              # AI agent stubs (planner, generator, healer, failure_analyzer)
├── mcp/                 # MCP server stubs (browser, filesystem, tool_registry)
├── reports/             # html, screenshots, videos, traces, logs
├── .github/
│   ├── copilot-instructions.md
│   └── workflows/
│       └── playwright-tests.yml
├── conftest.py          # Pytest fixtures (browser, page, api_request_context)
├── pytest.ini
├── requirements.txt
├── .env.example
├── .gitignore
├── command.md           # Step-by-step commands from scratch
├── command.html         # HTML version of command.md
└── README.md
```

## Technology Stack

- Python 3
- Playwright for Python (Chromium)
- Pytest
- python-dotenv (environment configuration)
- LangChain & LangGraph (`langchain`, `langchain-core`, `langchain-groq`, `langchain-google-genai`, `langchain-nvidia-ai-endpoints`)

## Installation

```bash
# Clone or navigate to the project folder
cd python-playwright-intelligent-framework

# Install Python dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

## Environment Setup

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```
2. Edit `.env` and add your values:
   ```
   BASE_URL=https://opensource-demo.orangehrmlive.com
   BROWSER=chromium
   HEADLESS=true
   TIMEOUT=30000
   API_BASE_URL=https://reqres.in/api
   USERNAME=Admin
   PASSWORD=admin123
   ```
3. Never commit `.env` — it is listed in `.gitignore`.

## Run Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run only UI tests
pytest tests/ui

# Run only API tests
pytest tests/api

# Run only E2E tests
pytest tests/e2e

# Run a specific test file
pytest tests/ui/test_login.py
```

## Test Coverage

### UI Tests (OrangeHRM demo)
- Valid login with correct credentials
- Invalid username / invalid password
- Empty username / empty password / both fields empty
- Page title verification
- Logo visibility
- Username/password/login button presence
- Login button text
- Dashboard loads after login
- Dashboard header visibility
- Sidebar PIM and Admin menu visibility
- Navigate to PIM and Admin pages
- Dashboard URL verification
- User management navigation
- Add button visibility
- Create user form fields
- Save button visibility
- Create user with random data
- Table rows existence

### API Tests (ReqRes)
- Login success and invalid credentials
- Login endpoint availability
- User registration
- Login response token verification
- Missing password/email handling
- Get users list and single user
- User not found (404)
- Create, update (PUT), patch, delete user
- User schema validation
- Users list is array
- Response time checks
- Invalid endpoint handling
- User has email and first name
- Employee CRUD and schema validation
- Employee list is array
- Employee response time
- Employee has first and last name
- Invalid employee endpoint

### E2E Tests
- Login and navigate to Admin
- Login and navigate to PIM
- Full login flow
- Invalid login stays on login page
- Dashboard sidebar items
- Login and create employee flow
- Employee search flow
- Employee update flow
- Full employee CRUD flow

## Page Object Model (POM)

Pages are located in `pages/`. Each page is a Python class that wraps Playwright locators and actions:

- `LoginPage` — login form interactions
- `DashboardPage` — dashboard validation and navigation
- `UserPage` — user management form

Reusable components in `pages/components/`:
- `Header`
- `Sidebar`
- `Modal`
- `DataTable`

## Fixtures

Defined in `conftest.py`:
- `browser` — launches Chromium (headless by default)
- `page` — creates a new browser page with timeout
- `api_request_context` — Playwright API request context

Additional fixtures in `fixtures/`:
- `auth_token`
- `test_user`
- `sample_employee`
- `headless_browser`

## Configuration

`config/settings.py` reads from `.env` using python-dotenv:
- `BASE_URL` — target application URL
- `BROWSER` — browser name (chromium)
- `HEADLESS` — run headless or headed
- `TIMEOUT` — default timeout in ms
- `API_BASE_URL` — API base URL
- `USERNAME` / `PASSWORD` — demo credentials
- AI keys: `Grock Key`, `Google gemoni key`, `NVDIA Key`, `NVDIA Test key`

`config/constants.py` — hard-coded test constants (valid/invalid credentials, URL parts).

## Test Data

- `data/test_data.json` — static test data
- `data/users.json` — valid/invalid user credentials
- `data/data_factory.py` — dynamic data generation (random users, employees)
- `utils/data_generator.py` — random strings, emails, users, employees

## Utilities

- `utils/logger.py` — configured Python logger
- `utils/waits.py` — wait for selector and navigation
- `utils/screenshot.py` — capture full-page screenshots
- `utils/assertions.py` — assert_equal, assert_true, assert_contains
- `utils/data_generator.py` — random test data helpers

## AI Agents (LangChain + LangGraph)

LangChain-powered agent classes in `agents/`:
- `BaseAIAgent` (`agents/base_agent.py`) — provider/model factory (Groq, Google Gemini, NVIDIA NIM), prompt loading from `prompts/`, structured Pydantic outputs via `create_agent` + `ToolStrategy`, and graceful offline fallback
- `PlannerAgent` (`agents/planner_agent.py`) — generates structured positive, negative, and boundary UI/API/E2E scenarios
- `GeneratorAgent` (`agents/generator_agent.py`) — drafts POM/API Pytest code after inspecting repository modules via read-only tools (`requires_approval=True`)
- `FailureAnalyzerAgent` (`agents/failure_analyzer_agent.py`) — classifies failures into the 6 root-cause categories
- `HealerAgent` (`agents/healer_agent.py`) — proposes reviewed alternative locators (`requires_approval=True`)
- `QAAgentOrchestrator` (`agents/workflow.py`) — LangGraph `StateGraph` coordinating `plan`, `generate`, `analyze`, and `heal` flows

Run the agent demo with `python run_agents.py` (supports `--mode`, `--provider`, `--model`, `--story`). When no LLM key or service is reachable, agents degrade gracefully to deterministic fallback responses.

## MCP Integration

Interfaces in `mcp/`:
- `BrowserServer` (`mcp/browser_server.py`) — browser server interface stub
- `FilesystemServer` (`mcp/filesystem_server.py`) — restricted read-only workspace file inspection (blocks `.env` and path traversal)
- `ToolRegistry` (`mcp/tool_registry.py`) — in-memory tool registry backing LangChain agent tools

## Prompt Templates

Versioned prompts in `prompts/`:
- `v1_test_generation.md`
- `v2_api_validation.md`
- `v3_failure_analysis.md`
- `v4_self_healing.md`
- `templates/ui_test_template.md`
- `templates/api_test_template.md`

## CI/CD

GitHub Actions workflow at `.github/workflows/playwright-tests.yml`:
- Runs on push, pull request, and schedule
- Sets up Python 3.11
- Installs dependencies and Playwright browsers
- Executes `pytest -v`
- Uploads `reports/` as artifacts

## Copilot Instructions

Project-specific guidelines at `.github/copilot-instructions.md` covering Python standards, Playwright best practices, Pytest standards, POM architecture, API automation, test data, exception handling, logging, naming conventions, and AI code review.

## Command Reference

`command.md` and `command.html` provide step-by-step commands from scratch:
- Create and activate a virtual environment
- Install dependencies and Playwright browsers
- Set up `.env`
- Run tests, collect tests, generate HTML reports
- Deactivate the environment

## Reporting

Test artifacts are stored in `reports/`:
- `html/` — HTML reports
- `screenshots/` — captured screenshots
- `videos/` — test videos
- `traces/` — Playwright traces
- `logs/` — execution logs

## Sample Application

UI tests target OrangeHRM demo: https://opensource-demo.orangehrmlive.com

API tests use ReqRes: https://reqres.in/api

Demo credentials are configurable via `.env` (default: Admin / admin123).

## Notes

- UI and API tests require network access to the target applications.
- Pytest collection passes offline; test execution needs reachable endpoints.
- Never hard-code secrets — use `.env` and environment variables.
- The framework runs without AI/LLM services for conventional UI/API tests.
- All Python source files are fully commented for maintainability.
