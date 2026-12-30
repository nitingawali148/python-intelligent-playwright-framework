"""
agents/generator_agent.py

LangChain-powered Generator Agent for POM-compliant Python Playwright test generation.

Uses read-only tools to inspect existing page objects (pages/), API clients (api/),
assertions, and fixtures so generated tests follow project conventions.
Never writes or modifies files automatically; generated code requires human review.
"""

import json
from typing import Any, Literal

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from agents.base_agent import BaseAIAgent, load_prompt_text
from agents.tools import get_framework_tools


class GeneratedTestOutput(BaseModel):
    """Structured test code output returned by GeneratorAgent."""

    test_name: str = Field(description="Pytest function name starting with test_.")
    test_type: Literal["ui", "api", "e2e"] = Field(description="Automation test layer.")
    target_file_suggestion: str = Field(
        description="Suggested destination test file path under tests/."
    )
    imports_used: list[str] = Field(
        default_factory=list,
        description="Existing framework modules imported in the snippet.",
    )
    code: str = Field(
        description="Complete Python Playwright/Pytest code following Arrange-Act-Assert."
    )


_GENERATE_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "human",
            "Generate Python Playwright/Pytest automation code for the scenario below.\n"
            "First inspect relevant page objects (pages/), API clients (api/), or templates "
            "using your read-only tools so imports and method names match the repository.\n\n"
            "Target Test Layer: {test_type}\n"
            "Scenario:\n{scenario}\n\n"
            "Reference Template:\n{template_text}",
        )
    ]
)


class GeneratorAgent(BaseAIAgent):
    """LangChain agent responsible for converting scenarios into Python Playwright tests."""

    def __init__(
        self,
        llm: BaseChatModel | None = None,
        provider: str | None = None,
        model_name: str | None = None,
        temperature: float | None = None,
    ):
        """Initialise GeneratorAgent with framework rules and read-only tools."""
        super().__init__(
            llm=llm,
            provider=provider,
            model_name=model_name,
            temperature=temperature,
        )
        self.ui_template = load_prompt_text("templates/ui_test_template.md")
        self.api_template = load_prompt_text("templates/api_test_template.md")
        self.api_spec = load_prompt_text("v2_api_validation.md")
        self.system_prompt = (
            "You are a Senior Python Playwright SDET.\n"
            "Generate clean Python 3 Pytest code following:\n"
            "- Page Object Model from pages/ for UI/E2E tests\n"
            "- BaseClient / AuthClient / endpoints from api/ for API tests\n"
            "- Fixtures from conftest.py (page or api_request_context)\n"
            "- utils.assertions.Assertions and Arrange-Act-Assert comments\n"
            "- Role/label locators for any new locators; NEVER use time.sleep() or hard-coded secrets.\n"
            "Do not claim code was executed; output is a draft requiring engineer review."
        )
        self.tools = get_framework_tools(include_prompts=True)

    def _fallback_code(
        self,
        scenario: str,
        test_type: str,
        error: str | None = None,
    ) -> dict[str, Any]:
        """Return deterministic POM/API stub test code when LLM is unavailable."""
        if test_type == "api":
            code = (
                "from api.clients.base_client import BaseClient\n"
                "from api.endpoints.user_endpoints import UserEndpoints\n"
                "from config.settings import Settings\n"
                "from utils.assertions import Assertions\n\n\n"
                "def test_generated_api_scenario(api_request_context):\n"
                f'    """Draft test for: {scenario}"""\n'
                "    # Arrange\n"
                "    client = BaseClient(api_request_context, Settings.API_BASE_URL)\n"
                "    # Act\n"
                "    response = client.get(UserEndpoints.USERS)\n"
                "    # Assert\n"
                '    Assertions.assert_equal(response.status, 200, "Expected 200 OK")\n'
            )
            imports = [
                "api.clients.base_client.BaseClient",
                "api.endpoints.user_endpoints.UserEndpoints",
                "config.settings.Settings",
                "utils.assertions.Assertions",
            ]
            target = "tests/api/test_generated_api.py"
            test_name = "test_generated_api_scenario"
        else:
            code = (
                "from pages.login_page import LoginPage\n"
                "from config.constants import Constants\n"
                "from utils.assertions import Assertions\n\n\n"
                "def test_generated_ui_scenario(page):\n"
                f'    """Draft test for: {scenario}"""\n'
                "    # Arrange\n"
                "    login_page = LoginPage(page)\n"
                "    login_page.navigate()\n"
                "    # Act\n"
                "    login_page.login(Constants.VALID_USERNAME, Constants.VALID_PASSWORD)\n"
                "    # Assert\n"
                '    Assertions.assert_true(Constants.DASHBOARD_URL_PART in page.url, "Expected dashboard")\n'
            )
            imports = [
                "pages.login_page.LoginPage",
                "config.constants.Constants",
                "utils.assertions.Assertions",
            ]
            target = "tests/ui/test_generated_ui.py"
            test_name = "test_generated_ui_scenario"

        return {
            "test_name": test_name,
            "test_type": test_type if test_type in ("ui", "api", "e2e") else "ui",
            "target_file_suggestion": target,
            "imports_used": imports,
            "code": code,
            "requires_approval": True,
            **self._meta(fallback_used=True, error=error),
        }

    def generate(
        self,
        scenario: str | dict[str, Any],
        test_type: str = "ui",
    ) -> dict[str, Any]:
        """
        Convert a scenario string or scenario dict into draft Python Playwright code.

        Args:
            scenario: Test scenario description or structured dictionary from PlannerAgent.
            test_type: Target layer ("ui", "api", or "e2e"). Overridden if scenario dict
                       specifies "layer".

        Returns:
            dict: Contains code, test_name, test_type, target_file_suggestion,
                  imports_used, requires_approval=True, and metadata.
        """
        if isinstance(scenario, dict):
            resolved_type = str(scenario.get("layer", test_type)).lower()
            scenario_text = json.dumps(scenario, indent=2)
        else:
            resolved_type = str(test_type).lower()
            scenario_text = str(scenario or "").strip()

        if resolved_type not in ("ui", "api", "e2e"):
            resolved_type = "ui"

        if not scenario_text:
            return self._fallback_code("empty scenario", resolved_type, error="Empty scenario.")

        template_text = (
            f"{self.api_template}\n\n{self.api_spec}".strip()
            if resolved_type == "api"
            else self.ui_template
        )

        parsed, error = self._run_structured(
            prompt_template=_GENERATE_PROMPT,
            prompt_vars={
                "test_type": resolved_type,
                "scenario": scenario_text,
                "template_text": template_text,
            },
            system_prompt=self.system_prompt,
            response_schema=GeneratedTestOutput,
            tools=self.tools,
        )
        if parsed is None:
            return self._fallback_code(scenario_text, resolved_type, error=error)

        return {
            **parsed.model_dump(),
            "requires_approval": True,
            **self._meta(fallback_used=False),
        }
