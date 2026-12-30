# Copilot Instructions

## Python coding standards
- Use Python 3 only
- Use snake_case for functions and variables
- Use PascalCase for classes
- Add type hints where appropriate
- Add docstrings to all functions and classes

## Playwright best practices
- Use Page Object Model
- Use role-based and label-based locators
- Avoid hard-coded sleeps
- Avoid brittle XPath locators
- Use auto-waiting

## Pytest standards
- Use Arrange, Act, Assert pattern
- Use fixtures for setup and teardown
- One assertion per test where possible
- Test function names start with test_

## POM architecture
- Page classes in pages/
- Component classes in pages/components/
- Each page has its own class

## API automation
- Reusable clients in api/clients/
- Endpoints in api/endpoints/
- Schemas in api/schemas/

## Test data management
- JSON files in data/
- Data factories for dynamic data
- No hard-coded secrets

## Exception handling
- Use try/except where needed
- Never silently ignore errors

## Logging
- Use utils/logger.py
- Do not log secrets

## Naming conventions
- Test files: test_*.py
- Page files: *_page.py
- Component files: lowercase

## Reusable components
- Header, Sidebar, Modal, DataTable in pages/components/

## AI-generated code review
- Review all AI-generated code before merging
- Never auto-apply self-healing changes
