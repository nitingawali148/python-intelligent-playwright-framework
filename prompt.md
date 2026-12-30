# Project: Python-Based Intelligent Playwright Automation Framework

## 1. Role and Objective

Act as a Senior Python Automation Architect, SDET Lead, Playwright Expert and AI Automation Engineer.

Design and implement a complete, production-ready, scalable and maintainable automation framework using:

- Python 3
- Playwright for Python
- Pytest
- Page Object Model (POM)
- REST API automation
- LangChain for AI orchestration
- MCP (Model Context Protocol)
- GitHub Copilot instructions
- Python logging
- Allure / Pytest HTML reporting
- GitHub Actions for CI/CD

The framework must support traditional automation as well as AI-assisted Quality Engineering workflows.

IMPORTANT: Use Python throughout the project. Do not generate TypeScript, JavaScript or Node.js implementation files.

## 2. Project Structure

Create the exact folder and file structure specified in the project architecture.

Do not rename, remove or merge the requested folders.

Every Python module must contain meaningful implementation, appropriate imports, documentation and working examples.

Do not create empty placeholder files.

If a feature requires external credentials or services, implement a working local configuration and a clearly documented integration interface.

## 3. UI Automation Layer

Implement Playwright UI automation using the Page Object Model.

Requirements:

- Browser support: Chromium, Firefox and WebKit.
- Headless and headed execution.
- Configurable browser and execution timeout.
- Reusable page objects.
- Reusable UI components.
- Role-based and label-based locators.
- Stable locator strategy.
- Auto-waiting.
- Screenshot capture on failure.
- Video recording support.
- Trace recording.
- Browser context isolation.
- Parallel execution using Pytest workers.

Create sample automation for:
- Login.
- Dashboard validation.
- User management.
- Employee creation.
- Employee search.
- Employee update.

Use the Arrange, Act and Assert pattern.

Avoid hard-coded sleeps and brittle XPath locators.

## 4. API Automation Layer

Implement a reusable REST API automation architecture.

Requirements:

- GET, POST, PUT, PATCH and DELETE.
- Authentication and token handling.
- Common request headers.
- Environment-specific base URLs.
- Request and response logging.
- Status code validation.
- Response body validation.
- JSON schema validation.
- Positive and negative test scenarios.
- Invalid payload handling.
- Unauthorized access validation.
- API response-time checks.

Use Playwright APIRequestContext or a consistent Python HTTP client abstraction.

Create reusable API clients, endpoint definitions and schema validation modules.

## 5. Fixtures and Configuration

Implement reusable Pytest fixtures.

Include:

- Browser fixture.
- Page fixture.
- API request fixture.
- Authentication fixture.
- Environment configuration fixture.
- Test data fixture.
- Setup and teardown.
- Cleanup of created test records.

Support:
- QA.
- Staging.
- Production-safe read-only checks.

Use environment variables and .env files for configuration.

Never commit passwords, access tokens or other secrets.

## 6. Test Data Management

Implement a centralized test data management approach.

Include:

- JSON-based test data.
- Dynamic test data generation.
- Unique email generation.
- Randomized employee information.
- Data factories.
- Test data isolation.
- Cleanup utilities.

Tests should not depend on execution order.

## 7. AI Agent Orchestration

Implement an AI agent architecture using LangChain.

Create these agents:

### Planner Agent
Responsibilities:
- Read user stories and acceptance criteria.
- Understand business workflows.
- Identify testable requirements.
- Generate positive, negative and boundary test scenarios.
- Identify UI and API coverage.
- Identify missing test coverage.

### Generator Agent
Responsibilities:
- Convert test scenarios into Python Playwright code.
- Follow the existing Page Object Model.
- Reuse existing fixtures and utilities.
- Generate UI and API automation tests.
- Follow framework coding standards.
- Avoid duplicate implementations.

### Failure Analyzer Agent
Responsibilities:
- Read Pytest execution results.
- Analyze screenshots, traces and logs.
- Identify possible root causes.
- Classify failures into:
  1. Application defect.
  2. Automation defect.
  3. Locator issue.
  4. Test data issue.
  5. Environment issue.
  6. Infrastructure issue.
- Generate an understandable failure analysis report.

### Healer Agent
Responsibilities:
- Detect locator-related failures.
- Inspect current page evidence.
- Suggest alternative locators.
- Validate proposed locator changes.
- Generate a proposed code patch.
- Preserve the original locator and failure evidence.

IMPORTANT:
Never automatically overwrite working test code without review.

Self-healing proposals must be validated and approved by an engineer before permanent adoption.

## 8. MCP Integration

Implement an MCP integration layer.

Provide separate tool interfaces for:

- Browser interaction.
- Filesystem inspection.
- Test execution.
- Log retrieval.
- Screenshot retrieval.

Use appropriate MCP Python SDK interfaces and document server configuration.

Apply restricted filesystem access and least-privilege tool permissions.

The agents should use tools only when required.

## 9. GitHub Copilot Instructions

Create:

.github/copilot-instructions.md

Include project-specific rules for:

- Python coding standards.
- Playwright best practices.
- Pytest standards.
- POM architecture.
- API automation.
- Test data management.
- Exception handling.
- Logging.
- Naming conventions.
- Reusable components.
- AI-generated code review.

All generated code must follow these instructions.

## 10. Prompt Versioning

Implement version-controlled prompt templates.

Create:

- v1_test_generation.md
- v2_api_validation.md
- v3_failure_analysis.md
- v4_self_healing.md

Every prompt must define:

- Objective.
- Required inputs.
- Instructions.
- Expected output.
- Constraints.
- Validation criteria.

Maintain prompts as separate Markdown files.

## 11. Reporting and Observability

Implement detailed test reporting.

Include:

- Total tests.
- Passed tests.
- Failed tests.
- Skipped tests.
- Execution duration.
- Failure details.
- Screenshots.
- Traces.
- Videos.
- Execution logs.

Use Allure or Pytest HTML reporting.

Generate a structured failure analysis report.

Do not expose credentials or sensitive information in logs or reports.

## 12. CI/CD Integration

Create a GitHub Actions workflow.

Implement:

1. Repository checkout.
2. Python installation.
3. Dependency installation.
4. Playwright browser installation.
5. Environment configuration.
6. Smoke test execution.
7. Regression test execution.
8. Report generation.
9. Artifact publishing.

Support execution based on branches, pull requests and scheduled workflows.

Do not run destructive production tests.

## 13. Sample Application

Use OrangeHRM demo application as the sample UI automation target.

Application:
https://opensource-demo.orangehrmlive.com/

Create sample scenarios for:

- Login with valid credentials.
- Login with invalid credentials.
- Dashboard validation.
- Navigation validation.
- User management.
- Employee management.

Keep demo credentials configurable rather than hard-coded.

For API examples, use a documented mock API or configurable test endpoint. Do not assume OrangeHRM provides public API access for every example.

## 14. Testing and Validation

After implementation:

- Install dependencies.
- Validate imports.
- Run Pytest collection.
- Execute framework unit tests.
- Execute sample UI tests when the target application is reachable.
- Execute API tests against the configured endpoint.
- Validate reporting.
- Validate configuration loading.
- Check that all requested folders and modules exist.

Do not claim that a test passed unless it was actually executed successfully.

## 15. Documentation

Create a detailed README.md covering:

- Framework architecture.
- Technology stack.
- Folder structure.
- Installation.
- Environment setup.
- Browser installation.
- Test execution commands.
- UI automation.
- API automation.
- Page Object Model.
- Fixtures.
- Test data.
- AI agents.
- MCP configuration.
- Self-healing workflow.
- Reporting.
- CI/CD.
- Troubleshooting.

Include Mermaid diagrams for:

1. Overall framework architecture.
2. UI automation execution.
3. API automation execution.
4. AI agent orchestration.
5. MCP integration.
6. Failure analysis and self-healing.
7. CI/CD pipeline.
8. End-to-end automation workflow.

## 16. Implementation Rules

Follow these mandatory rules:

1. Use Python for all implementation.
2. Maintain the exact requested folder structure.
3. Follow POM and modular architecture.
4. Use reusable functions and classes.
5. Avoid duplicate code.
6. Use type hints where appropriate.
7. Include meaningful docstrings.
8. Implement proper exception handling.
9. Never hard-code secrets.
10. Keep UI, API and AI layers independent.
11. Make AI functionality configurable.
12. Provide graceful fallback when AI services are unavailable.
13. Make the framework runnable without an LLM for conventional UI/API tests.
14. Add unit tests for framework utilities and agent logic.
15. Never silently apply AI-generated self-healing changes.

## 17. Final Deliverables

Generate the complete project with:

- All requested directories.
- All required Python files.
- Working sample UI tests.
- Working sample API tests.
- Page Object classes.
- Reusable fixtures.
- Configuration management.
- Test data utilities.
- AI agent implementations.
- MCP integration interfaces.
- Copilot instructions.
- Versioned prompt templates.
- CI/CD workflow.
- Reporting implementation.
- README documentation.
- Mermaid architecture diagrams.

## 18. Execution Strategy

Do not generate the entire project as one large code block.

Work in implementation phases:

Phase 1: Create repository structure and configuration.

Phase 2: Implement Pytest fixtures and Playwright core.

Phase 3: Implement UI automation and Page Objects.

Phase 4: Implement API automation.

Phase 5: Implement utilities and test data.

Phase 6: Implement reporting and CI/CD.

Phase 7: Implement AI agents and prompt versioning.

Phase 8: Implement MCP integration.

Phase 9: Implement failure analysis and self-healing suggestions.

Phase 10: Execute validation, fix issues and complete documentation.

At the end of each phase:
- List files created.
- Explain implementation.
- Run relevant validation.
- Report actual test results.
- Identify pending work.

Begin with Phase 1 and continue sequentially until the complete framework is implemented.

The final result must be a real, modular, executable Python automation framework, not just an architecture demonstration or collection of sample code.