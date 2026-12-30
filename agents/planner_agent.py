"""
agents/planner_agent.py

LangChain-powered Planner Agent for AI-assisted test planning.

Reads user stories and acceptance criteria, inspects existing tests via
read-only tools when helpful, and generates structured positive, negative,
and boundary test scenarios across UI, API, and E2E layers.
"""

from typing import Any, Literal

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from agents.base_agent import BaseAIAgent, load_prompt_text
from agents.tools import get_framework_tools


class PlannedScenario(BaseModel):
    """Structured test scenario produced by PlannerAgent."""

    name: str = Field(description="Concise snake_case test scenario identifier.")
    scenario_type: Literal["positive", "negative", "boundary"] = Field(
        description="Scenario classification."
    )
    layer: Literal["ui", "api", "e2e"] = Field(description="Target automation layer.")
    description: str = Field(description="Clear test scenario summary.")
    expected_result: str = Field(description="Expected system behavior.")


class PlanOutput(BaseModel):
    """Structured test plan schema returned by PlannerAgent."""

    scenarios: list[PlannedScenario] = Field(
        description="Positive, negative, and boundary test scenarios."
    )
    coverage: list[str] = Field(description="Covered layers such as ui, api, e2e.")
    missing_coverage: list[str] = Field(
        default_factory=list,
        description="Identified gaps or uncovered edge cases.",
    )


_PLAN_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "human",
            "Analyze the following user story and acceptance criteria.\n"
            "Optionally use read-only framework tools to inspect existing tests/pages "
            "before identifying missing coverage.\n\n"
            "User Story:\n{user_story}",
        )
    ]
)


class PlannerAgent(BaseAIAgent):
    """LangChain agent responsible for planning test scenarios from user stories."""

    def __init__(
        self,
        llm: BaseChatModel | None = None,
        provider: str | None = None,
        model_name: str | None = None,
        temperature: float | None = None,
    ):
        """Initialise PlannerAgent with prompt instructions and read-only tools."""
        super().__init__(
            llm=llm,
            provider=provider,
            model_name=model_name,
            temperature=temperature,
        )
        prompt_spec = load_prompt_text("v1_test_generation.md")
        self.system_prompt = (
            "You are a Senior QA Test Architect for a Python Playwright + Pytest framework.\n"
            "Follow the specification below and return structured positive, negative, and "
            "boundary scenarios without writing implementation code.\n\n"
            f"{prompt_spec}"
        ).strip()
        self.tools = get_framework_tools(include_prompts=False)

    def _fallback_plan(
        self,
        user_story: str,
        error: str | None = None,
    ) -> dict[str, Any]:
        """Return deterministic placeholder scenarios when LLM is unavailable."""
        story_preview = (user_story or "").strip() or "feature workflow"
        scenarios = [
            {
                "name": "test_valid_flow",
                "scenario_type": "positive",
                "layer": "ui",
                "description": f"Verify valid execution for: {story_preview}",
                "expected_result": "Action succeeds and expected UI/API state is reached.",
            },
            {
                "name": "test_invalid_input",
                "scenario_type": "negative",
                "layer": "ui",
                "description": f"Verify error handling with invalid inputs for: {story_preview}",
                "expected_result": "Validation error is shown and unauthorized state is blocked.",
            },
            {
                "name": "test_boundary_empty_values",
                "scenario_type": "boundary",
                "layer": "api",
                "description": f"Verify boundary/empty payload handling for: {story_preview}",
                "expected_result": "Boundary input returns controlled validation status.",
            },
        ]
        return {
            "scenarios": scenarios,
            "coverage": ["ui", "api"],
            "missing_coverage": [
                "Verify live LLM key or connectivity for story-specific gap analysis."
            ],
            **self._meta(fallback_used=True, error=error),
        }

    def plan(self, user_story: str) -> dict[str, Any]:
        """
        Generate positive, negative, and boundary test scenarios from a user story.

        Args:
            user_story: Natural language user story and acceptance criteria.

        Returns:
            dict: Contains scenarios, coverage, missing_coverage, ai_enabled,
                  provider, model, and fallback_used.
        """
        if not user_story or not str(user_story).strip():
            return self._fallback_plan("empty user story", error="Empty user_story provided.")

        parsed, error = self._run_structured(
            prompt_template=_PLAN_PROMPT,
            prompt_vars={"user_story": user_story.strip()},
            system_prompt=self.system_prompt,
            response_schema=PlanOutput,
            tools=self.tools,
        )
        if parsed is None:
            return self._fallback_plan(user_story, error=error)

        return {
            **parsed.model_dump(),
            **self._meta(fallback_used=False),
        }
