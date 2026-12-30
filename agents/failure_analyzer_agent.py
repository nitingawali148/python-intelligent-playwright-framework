"""
agents/failure_analyzer_agent.py

LangChain-powered Failure Analyzer Agent for root-cause classification of test failures.

Classifies execution evidence (messages, logs, traces, screenshots) into one of the six
framework categories defined in prompts/v3_failure_analysis.md.
Never modifies test code automatically.
"""

import json
from typing import Any, Literal

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from agents.base_agent import BaseAIAgent, load_prompt_text
from agents.tools import get_framework_tools

FailureCategory = Literal[
    "Application defect",
    "Automation defect",
    "Locator issue",
    "Test data issue",
    "Environment issue",
    "Infrastructure issue",
]


class FailureAnalysisOutput(BaseModel):
    """Structured root-cause classification output returned by FailureAnalyzerAgent."""

    category: FailureCategory = Field(description="One of the six allowed failure categories.")
    reason: str = Field(description="Concise technical explanation of the likely root cause.")
    evidence_summary: str = Field(
        description="Key facts extracted from the failure message, logs, or referenced files."
    )
    suggested_next_step: str = Field(
        description="Actionable diagnostic or remediation step for the engineer."
    )


_ANALYZE_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "human",
            "Analyze the following test failure evidence and classify its root cause.\n"
            "If a test or page file is referenced, you may inspect it with read-only tools.\n\n"
            "Failure Evidence:\n{failure_details}",
        )
    ]
)


class FailureAnalyzerAgent(BaseAIAgent):
    """LangChain agent responsible for classifying pytest test failures."""

    def __init__(
        self,
        llm: BaseChatModel | None = None,
        provider: str | None = None,
        model_name: str | None = None,
        temperature: float | None = None,
    ):
        """Initialise FailureAnalyzerAgent with v3 analysis rules and read-only tools."""
        super().__init__(
            llm=llm,
            provider=provider,
            model_name=model_name,
            temperature=temperature,
        )
        prompt_spec = load_prompt_text("v3_failure_analysis.md")
        self.system_prompt = (
            "You are a Senior SDET Failure Triage Engineer.\n"
            "Classify the failure strictly into one of the six allowed categories and "
            "never modify source files.\n\n"
            f"{prompt_spec}"
        ).strip()
        self.tools = get_framework_tools(include_prompts=False)

    def _fallback_analysis(
        self,
        failure: dict[str, Any] | str,
        error: str | None = None,
    ) -> dict[str, Any]:
        """Classify failure deterministically via keyword heuristics when offline."""
        text = (
            json.dumps(failure, default=str) if isinstance(failure, dict) else str(failure or "")
        ).lower()

        if any(token in text for token in ("locator", "selector", "not found", "waiting for")):
            category: FailureCategory = "Locator issue"
            reason = "Target UI locator was not found or timed out waiting for the element."
            next_step = "Inspect page HTML and run HealerAgent for an approved locator proposal."
        elif any(token in text for token in ("enotfound", "429", "502", "503", "connection")):
            category = "Environment issue"
            reason = "External target host or network dependency returned an availability/rate error."
            next_step = "Verify target endpoint reachability, DNS, and rate-limit status."
        elif any(token in text for token in ("executable doesn't exist", "playwright install")):
            category = "Infrastructure issue"
            reason = "Playwright browser binary or runner dependency is missing."
            next_step = "Install browser binaries via `playwright install chromium`."
        elif any(token in text for token in ("credential", "invalid user", "401", "403")):
            category = "Test data issue"
            reason = "Authentication credentials or test payload data were rejected."
            next_step = "Verify demo credentials and test payloads in .env and data/."
        else:
            category = "Automation defect"
            reason = "Assertion or timing failure in test automation logic."
            next_step = "Review test trace, screenshot, and synchronization waits."

        return {
            "category": category,
            "reason": reason,
            "evidence_summary": (
                failure.get("message", str(failure))
                if isinstance(failure, dict)
                else str(failure)
            ),
            "suggested_next_step": next_step,
            **self._meta(fallback_used=True, error=error),
        }

    def analyze(self, failure: dict[str, Any] | str) -> dict[str, Any]:
        """
        Classify a pytest failure into a root-cause category.

        Args:
            failure: Dictionary (test, message, screenshot, logs) or plain failure text.

        Returns:
            dict: Contains category, reason, evidence_summary, suggested_next_step,
                  and metadata.
        """
        details = (
            json.dumps(failure, indent=2, default=str)
            if isinstance(failure, dict)
            else str(failure or "").strip()
        )
        if not details:
            return self._fallback_analysis("empty failure details", error="Empty failure input.")

        parsed, error = self._run_structured(
            prompt_template=_ANALYZE_PROMPT,
            prompt_vars={"failure_details": details},
            system_prompt=self.system_prompt,
            response_schema=FailureAnalysisOutput,
            tools=self.tools,
        )
        if parsed is None:
            return self._fallback_analysis(failure, error=error)

        return {
            **parsed.model_dump(),
            **self._meta(fallback_used=False),
        }
