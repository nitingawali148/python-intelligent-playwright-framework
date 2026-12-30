# 🎭 Python Playwright Intelligent QA Framework

A beginner-friendly test automation framework using **Python**, **Playwright**, and **Pytest**, following the **Page Object Model (POM)** and **Arrange-Act-Assert** pattern. Enhanced with **LangChain** AI agents, **LangGraph** orchestration, **MCP** server interfaces, versioned prompt templates, and **GitHub Actions** CI/CD.

Targets the **OrangeHRM demo** for UI tests and **ReqRes** for API examples.

---

## 📋 Table of Contents

- [Features](#-features)
- [Folder Structure](#-folder-structure)
- [Architecture Diagram](#-architecture-diagram)
- [Agent Flow Diagram](#-agent-flow-diagram)
- [Technology Stack](#-technology-stack)
- [Installation](#-installation)
- [Environment Setup](#-environment-setup)
- [Running Tests](#-running-tests)
- [Test Coverage](#-test-coverage)
- [Page Object Model (POM)](#-page-object-model-pom)
- [Fixtures](#-fixtures)
- [Configuration](#-configuration)
- [Test Data](#-test-data)
- [Utilities](#-utilities)
- [AI Agents (LangChain + LangGraph)](#-ai-agents-langchain--langgraph)
- [MCP Integration](#-mcp-integration)
- [Prompt Templates](#-prompt-templates)
- [CI/CD](#-cicd)
- [Command Reference](#-command-reference)
- [Reporting](#-reporting)
- [Sample Application](#-sample-application)
- [Notes](#-notes)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Page Object Model** | UI structure separated from test logic in `pages/` and `pages/components/` |
| **Reusable API Clients** | `BaseClient` + `AuthClient` over Playwright `APIRequestContext` |
| **Centralized Config** | `.env` loaded via `config/settings.py` with python-dotenv |
| **Pytest Fixtures** | Isolated browser page and API context per test (`conftest.py`) |
| **LangChain AI Agents** | Planner, Generator, Failure Analyzer, Healer — with graceful offline fallback |
| **LangGraph Orchestrator** | `QAAgentOrchestrator` coordinating plan → generate → analyze → heal flows |
| **MCP Servers** | Browser, Filesystem, ToolRegistry server interfaces |
| **Versioned Prompts** | v1-v4 plus UI/API test templates in `prompts/` |
| **CI/CD** | GitHub Actions workflow running on push, PR, and schedule |
| **Safety First** | `requires_approval=True` on agent code/locator proposals — nothing applied silently |

---

## 📁 Folder Structure

```
python-playwright-intelligent-framework/
├── .github/
│   ├── copilot-instructions.md
│   └── workflows/
│       └── playwright-tests.yml
├── agents/
│   ├── __init__.py
│   ├── base_agent.py          # BaseAIAgent: LLM factory, prompt loading, structured output
│   ├── planner_agent.py       # PlannerAgent: test scenario planning
│   ├── generator_agent.py     # GeneratorAgent: POM/API test code generation
│   ├── failure_analyzer_agent.py  # FailureAnalyzerAgent: root-cause classification
│   ├── healer_agent.py        # HealerAgent: locator healing proposals
│   ├── tools.py               # Read-only LangChain tools (filesystem, prompts)
│   └── workflow.py            # QAAgentOrchestrator: LangGraph StateGraph
├── api/
│   ├── clients/
│   │   ├── base_client.py     # BaseClient: GET/POST/PUT/PATCH/DELETE
│   │   └── auth_client.py     # AuthClient: login endpoint
│   ├── endpoints/
│   │   ├── employee_endpoints.py
│   │   └── user_endpoints.py
│   └── schemas/
│       ├── employee_schema.py
│       └── user_schema.py
├── config/
│   ├── constants.py           # Test constants (credentials, URL parts)
│   ├── environments.py        # QA/Staging/Production URLs
│   └── settings.py            # .env loader via python-dotenv
├── data/
│   ├── data_factory.py        # Dynamic test data factories
│   ├── test_data.json         # Static test data
│   └── users.json             # Valid/invalid user credentials
├── fixtures/
│   ├── api_fixture.py
│   ├── auth_fixture.py
│   └── browser_fixture.py
├── mcp/
│   ├── __init__.py
│   ├── browser_server.py      # MCP BrowserServer stub
│   ├── filesystem_server.py   # MCP FilesystemServer (restricted read-only)
│   └── tool_registry.py       # MCP ToolRegistry
├── pages/
│   ├── dashboard_page.py
│   ├── login_page.py
│   ├── user_page.py
│   └── components/
│       ├── data_table.py
│       ├── header.py
│       ├── modal.py
│       └── sidebar.py
├── prompts/
│   ├── templates/
│   │   ├── api_test_template.md
│   │   └── ui_test_template.md
│   ├── v1_test_generation.md
│   ├── v2_api_validation.md
│   ├── v3_failure_analysis.md
│   └── v4_self_healing.md
├── reports/
│   ├── html/
│   ├── logs/
│   ├── screenshots/
│   ├── traces/
│   └── videos/
├── tests/
│   ├── api/
│   │   ├── test_authentication_api.py
│   │   ├── test_employee_api.py
│   │   └── test_user_api.py
│   ├── e2e/
│   │   ├── test_employee_workflow.py
│   │   └── test_user_workflow.py
│   └── ui/
│       ├── test_dashboard.py
│       ├── test_login.py
│       └── test_user_management.py
├── utils/
│   ├── assertions.py
│   ├── data_generator.py
│   ├── logger.py
│   ├── screenshot.py
│   └── waits.py
├── .env.example
├── .gitignore
├── CLAUDE.md
├── command.html
├── command.md
├── conftest.py               # Pytest fixtures: browser, page, api_request_context
├── prompt.md
├── pytest.ini
├── print_agents.py
├── requirements.txt
└── README.md
```

---

## 🏗️ Architecture Diagram

```mermaid
flowchart TB
    subgraph User["👤 User / CI"]
        U[("QA Engineer / GitHub Actions")]
    end

    subgraph Pytest["🧪 pytest Runner"]
        PT[("conftest.py fixtures")]
    end

    subgraph UI["🎭 UI Automation · pages/"]
        LP[login_page.py]
        DP[dashboard_page.py]
        UP[user_page.py]
        C[components/<br/>header, sidebar,<br/>modal, data_table]
    end

    subgraph API["🌐 API Automation · api/"]
        BC[base_client.py]
        AC[auth_client.py]
        EP[endpoints/<br/>user, employee]
        SC[schemas/<br/>user, employee]
    end

    subgraph AG["🤖 LangChain Agents · agents/"]
        PA[1 · Planner]
        GA[2 · Generator]
        FA[3 · Failure Analyzer]
        HA[4 · Healer]
        BA[base_agent.py]
        WF[workflow.py<br/>LangGraph StateGraph]
    end

    subgraph MCP["🔌 MCP Layer · mcp/"]
        BS[browser_server.py]
        FS[filesystem_server.py]
        TR[tool_registry.py]
    end

    subgraph Prompts["📄 Prompt Templates"]
        P1[v1_test_generation.md]
        P2[v2_api_validation.md]
        P3[v3_failure_analysis.md]
        P4[v4_self_healing.md]
        PTmpl[templates/ui_test_template.md,<br/>api_test_template.md]
    end

    subgraph Target["🎯 Target Applications"]
        OH[(OrangeHRM<br/>Demo Site)]
        RR[(ReqRes<br/>Demo API)]
    end

    subgraph Reports["📊 Reports"]
        R[html/, screenshots/,<br/>videos/, traces/, logs/]
    end

    U --> PT
    PT --> UI
    PT --> API
    UI --> OH
    API --> RR
    PT -.-> AG
    AG -.-> Prompts
    AG -.-> MCP
    MCP -.-> Reports
    PT --> R
```

---

## 🔄 Agent Flow Diagram

```mermaid
flowchart LR
    subgraph Entry["Entry Points"]
        US[("User Story<br/>or Failure")]
    end

    subgraph Planner["📋 PlannerAgent"]
        P[plan(user_story)<br/>→ scenarios + coverage]
    end

    subgraph Generator["🧪 GeneratorAgent"]
        G[generate(scenario)<br/>→ POM test code]
    end

    subgraph Analyzer["🔍 FailureAnalyzerAgent"]
        A[analyze(failure)<br/>→ category + reason]
    end

    subgraph Healer["🩹 HealerAgent"]
        H[suggest_locator<br/>→ proposed patch]
    end

    subgraph Safety["🛡️ Human Gate"]
        HG[requires_approval = True<br/>No silent auto-apply]
    end

    subgraph Execute["🧪 pytest Execution"]
        E[Run approved tests<br/>→ results + screenshots]
    end

    US --> P
    P --> G
    G --> HG
    HG --> E
    E --> A
    A --> H
    H --> HG
```

---

## 🛠️ Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Language | Python 3.11+ | All backend, automation, and agent code |
| Test Runner | pytest | Discovery, fixtures, execution, reporting |
| Browser Automation | Playwright (sync API) | Chromium UI tests |
| API Client | Playwright APIRequestContext | REST API tests |
| AI Orchestration | LangChain · LangGraph | Agent workflow, state graph |
| AI Schemas | Pydantic | Typed agent input/output validation |
| AI Providers | Groq · Google Gemini · NVIDIA NIM | LLM backends |
| Config | python-dotenv | Loads `.env` into `os.environ` |
| MCP | Plain Python classes | Browser, filesystem, tool registry stubs |
| Prompts | Markdown templates | v1-v4 + UI/API test templates |
| CI/CD | GitHub Actions | Install, browser install, pytest, artifacts |

---

## 🚀 Installation

### 1. Clone or Navigate to Project

```bash
cd python-playwright-intelligent-framework
```

### 2. Create and Activate Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

### 4. Set Up Environment

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Edit `.env` with your values:

```
BASE_URL=https://opensource-demo.orangehrmlive.com
BROWSER=chromium
HEADLESS=true
TIMEOUT=30000
API_BASE_URL=https://reqres.in/api
USERNAME=Admin
PASSWORD=admin123

# AI keys (optional - agents work without them)
Grock Key=your_groq_key
Google gemoni key=your_gemini_key
NVDIA Key=your_nvidia_key
NVDIA Test key=your_nvidia_test_key
```

> ⚠️ Never commit `.env` — it is listed in `.gitignore`.

---

## 🧪 Running Tests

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

# Run headed mode (browser visible)
pytest --headed

# Collect tests without running
pytest --collect-only -q
```

### Run LangChain Agent Demo

```bash
# All four agents in fallback mode
python run_agents.py

# Specific mode with story
python run_agents.py --mode generate --story "User login flow"

# Specify LLM provider
python run_agents.py --provider groq --model openai/gpt-oss-120b
```

---

## 📊 Test Coverage

### UI Tests (OrangeHRM demo)

| Module | File | Tests | Focus |
|--------|------|-------|-------|
| Login | `tests/ui/test_login.py` | 12 | Valid/invalid login, empty fields, page elements |
| Dashboard | `tests/ui/test_dashboard.py` | 7 | Dashboard load, sidebar navigation, URL checks |
| User Mgmt | `tests/ui/test_user_management.py` | 6 | Admin navigation, Add user form, save button |

### API Tests (ReqRes)

| Module | File | Tests | Focus |
|--------|------|-------|-------|
| Auth | `tests/api/test_authentication_api.py` | 7 | Login success/failure, registration, missing fields |
| User | `tests/api/test_user_api.py` | 15 | CRUD, schema, response time, negative cases |
| Employee | `tests/api/test_employee_api.py` | 13 | CRUD, schema, response time, negative cases |

### E2E Tests

| Module | File | Tests | Focus |
|--------|------|-------|-------|
| User Workflow | `tests/e2e/test_user_workflow.py` | 5 | Login → Admin/PIM navigation flows |
| Employee Workflow | `tests/e2e/test_employee_workflow.py` | 4 | Login → create/search/update employee flows |

**Total: 69 tests across 9 modules** (plus 10 agent unit tests = 79 collected by pytest)

---

## 🎭 Page Object Model (POM)

Pages are located in `pages/`. Each page is a Python class wrapping Playwright locators and actions:

| Page Class | File | Key Methods |
|------------|------|-------------|
| `LoginPage` | `pages/login_page.py` | `navigate()`, `login()`, `is_error_displayed()` |
| `DashboardPage` | `pages/dashboard_page.py` | `is_loaded()`, `click_pim()`, `click_admin()` |
| `UserPage` | `pages/user_page.py` | `click_add()`, `fill_user_form()`, `click_save()` |

**Reusable Components** in `pages/components/`:
- `Header` — logo, user dropdown
- `Sidebar` — menu item clicks
- `Modal` — visibility, close with Escape
- `DataTable` — row count, cell text

---

## 🔧 Fixtures

Defined in `conftest.py`:

| Fixture | Scope | Description |
|---------|-------|-------------|
| `playwright` | session | Playwright context manager |
| `browser` | function | Launches Chromium (headless by default) |
| `page` | function | Fresh browser page with timeout |
| `api_request_context` | function | Playwright API request context |

Additional fixtures in `fixtures/`:
- `auth_token` — placeholder authentication token
- `test_user` — default test user credentials
- `sample_employee` — sample employee payload
- `headless_browser` — headless mode flag

---

## ⚙️ Configuration

`config/settings.py` reads from `.env` using python-dotenv:

| Setting | Default | Description |
|---------|---------|-------------|
| `BASE_URL` | `https://opensource-demo.orangehrmlive.com` | Target application URL |
| `BROWSER` | `chromium` | Playwright browser name |
| `HEADLESS` | `true` | Run headless or headed |
| `TIMEOUT` | `30000` | Default timeout in ms |
| `API_BASE_URL` | `https://reqres.in/api` | API base URL |
| `USERNAME` | `Admin` | Demo username |
| `PASSWORD` | `admin123` | Demo password |
| `LLM_PROVIDER` | `` | `groq`, `gemini`, or `nvidia` |
| `LLM_MODEL` | `` | Explicit model identifier |
| `LLM_TEMPERATURE` | `0` | Sampling temperature |

**AI Keys** (loaded from `.env`, including space-separated legacy names):
- `Grock Key` → `GROQ_API_KEY`
- `Google gemoni key` → `GOOGLE_GEMINI_API_KEY`
- `NVDIA Key` → `NVIDIA_API_KEY`
- `NVDIA Test key` → `NVIDIA_TEST_API_KEY`

`Settings.has_ai_keys()` returns `True` if any AI key is present.

---

## 📦 Test Data

| File | Purpose |
|------|---------|
| `data/test_data.json` | Static test data (users, employees) |
| `data/users.json` | Valid/invalid user credentials |
| `data/data_factory.py` | Dynamic data generation (`build_user()`, `build_employee()`) |
| `utils/data_generator.py` | Random strings, emails, users, employees |

---

## 🛠️ Utilities

| Module | Purpose |
|--------|---------|
| `utils/logger.py` | Configured Python logger (`get_logger(name)`) |
| `utils/waits.py` | Wait helpers (`wait_for_selector`, `wait_for_navigation`) |
| `utils/screenshot.py` | Full-page screenshot capture (`Screenshot.capture()`) |
| `utils/assertions.py` | Assertion helpers (`assert_equal`, `assert_true`, `assert_contains`) |
| `utils/data_generator.py` | Random test data generation |

---

## 🤖 AI Agents (LangChain + LangGraph)

LangChain-powered agent classes in `agents/`:

```mermaid
flowchart TD
    BA[BaseAIAgent<br/>LLM factory + structured output]
    
    PA[PlannerAgent<br/>plan(user_story)]
    GA[GeneratorAgent<br/>generate(scenario)]
    FA[FailureAnalyzerAgent<br/>analyze(failure)]
    HA[HealerAgent<br/>suggest_locator()]
    
    WF[QAAgentOrchestrator<br/>LangGraph StateGraph]
    
    BA --> PA
    BA --> GA
    BA --> FA
    BA --> HA
    WF --> PA
    WF --> GA
    WF --> FA
    WF --> HA
```

| Agent | File | Purpose |
|-------|------|---------|
| `PlannerAgent` | `agents/planner_agent.py` | Generates structured positive, negative, boundary scenarios |
| `GeneratorAgent` | `agents/generator_agent.py` | Drafts POM/API Pytest code (`requires_approval=True`) |
| `FailureAnalyzerAgent` | `agents/failure_analyzer_agent.py` | Classifies failures into 6 root-cause categories |
| `HealerAgent` | `agents/healer_agent.py` | Proposes reviewed alternative locators (`requires_approval=True`) |
| `QAAgentOrchestrator` | `agents/workflow.py` | LangGraph `StateGraph` coordinating plan → generate → analyze → heal |

All agents degrade gracefully to deterministic fallback responses when no LLM key or service is reachable.

---

## 🔌 MCP Integration

Interfaces in `mcp/`:

```mermaid
flowchart LR
    FS[FilesystemServer<br/>list_files(), read()]
    BS[BrowserServer<br/>launch()]
    TR[ToolRegistry<br/>register(), get(), list_tools()]
    
    AG[LangChain Agents]
    
    AG --> FS
    AG --> BS
    AG --> TR
```

| Server | File | Purpose |
|--------|------|---------|
| `BrowserServer` | `mcp/browser_server.py` | Browser server interface stub |
| `FilesystemServer` | `mcp/filesystem_server.py` | Restricted read-only workspace inspection |
| `ToolRegistry` | `mcp/tool_registry.py` | In-memory tool registry backing LangChain tools |

> 🛡️ **Safety:** `FilesystemServer` blocks `.env` files, path traversal, and directories outside allowed roots.

---

## 📝 Prompt Templates

Versioned prompts in `prompts/`:

| File | Purpose |
|------|---------|
| `v1_test_generation.md` | Generate positive, negative, boundary test scenarios |
| `v2_api_validation.md` | Validate API requests, responses, status codes, JSON schemas |
| `v3_failure_analysis.md` | Analyze test failures, classify root-cause categories |
| `v4_self_healing.md` | Suggest alternative locators when a UI locator fails |
| `templates/ui_test_template.md` | Template for generating UI tests (Arrange-Act-Assert) |
| `templates/api_test_template.md` | Template for generating API tests (Arrange-Act-Assert) |

---

## 🔄 CI/CD

GitHub Actions workflow at `.github/workflows/playwright-tests.yml`:

```mermaid
graph TD
    Start[("Push / PR / Schedule")]
    CO[Checkout v3]
    PY[Setup Python 3.11]
    DI[Install dependencies]
    PB[Install Playwright browsers]
    TE[Run pytest]
    UP[Upload reports/ artifacts]
    
    Start --> CO
    CO --> PY
    PY --> DI
    DI --> PB
    PB --> TE
    TE --> UP
```

- Runs on push, pull request, and schedule
- Sets up Python 3.11
- Installs dependencies and Playwright browsers
- Executes `pytest -v`
- Uploads `reports/` as artifacts

---

## 📖 Command Reference

`command.md` and `command.html` provide step-by-step commands from scratch:

1. Create and activate virtual environment
2. Install dependencies and Playwright browsers
3. Set up `.env`
4. Run tests, collect tests, generate HTML reports
5. Run LangChain agents demo
6. Deactivate the environment

---

## 📊 Reporting

Test artifacts are stored in `reports/`:

| Directory | Contents |
|-----------|----------|
| `html/` | HTML test reports |
| `screenshots/` | Captured screenshots |
| `videos/` | Test videos |
| `traces/` | Playwright traces |
| `logs/` | Execution logs |

---

## 🌐 Sample Application

| Type | URL | Purpose |
|------|-----|---------|
| UI | https://opensource-demo.orangehrmlive.com | OrangeHRM demo |
| API | https://reqres.in/api | ReqRes demo API |

Demo credentials are configurable via `.env` (default: `Admin` / `admin123`).

---

## ⚠️ Notes

- UI and API tests require network access to the target applications.
- Pytest collection passes offline; test execution needs reachable endpoints.
- Never hard-code secrets — use `.env` and environment variables.
- The framework runs without AI/LLM services for conventional UI/API tests.
- All Python source files are fully commented for maintainability.
- Agent code/locator proposals require engineer approval before adoption (`requires_approval=True`).

---

## 📄 License

This project is provided as-is for educational and automation purposes.

---

<p align="center">
  Built with ❤️ using Python, Playwright, Pytest, LangChain, and LangGraph
</p>
