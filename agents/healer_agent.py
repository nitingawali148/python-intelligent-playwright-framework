"""
agents/healer_agent.py

LangChain-powered Healer Agent for proposing alternative Playwright locators.

Inspects broken selector evidence and HTML DOM, proposes a resilient role/label/attribute
locator and code patch, preserves the original locator, and ALWAYS enforces
requires_approval=True so changes are never silently applied.
"""

from typing import Any

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from agents.base_agent import BaseAIAgent, load_prompt_text
from agents.tools import get_framework_tools


class LocatorHealOutput(BaseModel):
    """Structured locator healing proposal returned by HealerAgent."""

    suggested_locator: str = Field(
        description="Proposed resilient Playwright locator (role, label, name, or id)."
    )
    locator_strategy: str = Field(
        description="Locator strategy used (e.g. role-based, label-based, id, name)."
    )
    reason: str = Field(
        description="Why the old locator failed and why the suggested locator is safer."
    )
    proposed_patch: str = Field(
        description="Proposed diff or replacement line for engineer review."
    )


_HEAL_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "human",
            "A Playwright UI locator failed. Inspect the evidence and propose a replacement.\n"
            "Prefer Playwright role-based, label-based, or stable semantic attributes over "
            "brittle XPath.\n\n"
            "Failed Locator: {old_locator}\n"
            "Error Message: {error_message}\n"
            "Page HTML Snippet:\n{page_html}",
        )
    ]
)


class HealerAgent(BaseAIAgent):
    """LangChain agent responsible for proposing reviewed locator repairs."""

    def __init__(
        self,
        llm: BaseChatModel | None = None,
        provider: str | None = None,
        model_name: str | None = None,
        temperature: float | None = None,
    ):
        """Initialise HealerAgent with v4 self-healing rules and read-only tools."""
        super().__init__(
            llm=llm,
            provider=provider,
            model_name=model_name,
            temperature=temperature,
        )
        prompt_spec = load_prompt_text("v4_self_healing.md")
        self.system_prompt = (
            "You are a Playwright Self-Healing Assistant.\n"
            "Propose a cleaner, non-XPath alternative locator that differs from the failed one "
            "when valid HTML evidence exists. Never write or modify repository files directly.\n\n"
            f"{prompt_spec}"
        ).strip()
        self.tools = get_framework_tools(include_prompts=False)

    def _fallback_heal(
        self,
        old_locator: str,
        page_html: str,
        error: str | None = None,
    ) -> dict[str, Any]:
        """Return safe non-mutating fallback proposal when LLM is unavailable."""
        return {
            "original_locator": old_locator,
            "suggested_locator": old_locator,
            "locator_strategy": "unchanged-fallback",
            "reason": "Offline fallback returned the original locator for manual review.",
            "proposed_patch": f"- {old_locator}\n+ {old_locator}",
            "requires_approval": True,
            **self._meta(fallback_used=True, error=error),
        }

    def suggest_locator(
        self,
        old_locator: str,
        page_html: str,
        error_message: str = "",
    ) -> dict[str, Any]:
        """
        Propose an alternative locator for a failed selector.

        Args:
            old_locator: The selector that failed during execution.
            page_html: Current page HTML snippet for context.
            error_message: Optional Playwright timeout or locator error message.

        Returns:
            dict: Contains original_locator, suggested_locator, locator_strategy,
                  reason, proposed_patch, requires_approval=True, and metadata.
        """
        if not old_locator or not str(page_html or "").strip():
            return self._fallback_heal(
                old_locator,
                page_html or "",
                error="Both old_locator and page_html are required.",
            )

        parsed, error = self._run_structured(
            prompt_template=_HEAL_PROMPT,
            prompt_vars={
                "old_locator": old_locator,
                "error_message": error_message or "Locator failed or timed out.",
                "page_html": page_html,
            },
            system_prompt=self.system_prompt,
            response_schema=LocatorHealOutput,
            tools=self.tools,
        )
        if parsed is None:
            return self._fallback_heal(old_locator, page_html, error=error)

        return {
            "original_locator": old_locator,
            **parsed.model_dump(),
            # Human-in-the-loop safety invariant: never allow silent auto-apply.
            "requires_approval": True,
            **self._meta(fallback_used=False),
        }
