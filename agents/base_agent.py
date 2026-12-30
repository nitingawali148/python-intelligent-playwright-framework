"""
agents/base_agent.py

Shared LangChain infrastructure for all QA AI agents:
- Provider and model resolution from config.settings.Settings
- Chat model factory (Groq, Google Gemini, NVIDIA NIM)
- Versioned prompt loading from prompts/
- LangChain create_agent execution with ToolStrategy structured outputs
- Graceful exception-safe fallback when keys or services are unavailable
"""

from pathlib import Path
from typing import Any, Sequence, TypeVar

from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel

from config.settings import Settings
from utils.logger import get_logger

SchemaT = TypeVar("SchemaT", bound=BaseModel)

PROVIDER_DEFAULT_MODELS: dict[str, str] = {
    "groq": "openai/gpt-oss-120b",
    "gemini": "gemini-2.5-flash",
    "nvidia": "nvidia/llama-3.3-nemotron-super-49b-v1",
}

_PROMPTS_DIR = Path(__file__).resolve().parent.parent / "prompts"


def load_prompt_text(relative_path: str) -> str:
    """Load a prompt markdown file from prompts/ (empty string if missing)."""
    prompt_path = (_PROMPTS_DIR / relative_path).resolve()
    try:
        prompt_path.relative_to(_PROMPTS_DIR.resolve())
    except ValueError:
        return ""
    if not prompt_path.is_file():
        return ""
    return prompt_path.read_text(encoding="utf-8")


def _get_provider_key(provider: str) -> str:
    """Return the configured API key for a normalized provider name."""
    if provider == "groq":
        return Settings.GROQ_API_KEY
    if provider == "gemini":
        return Settings.GOOGLE_GEMINI_API_KEY
    if provider == "nvidia":
        return Settings.NVIDIA_API_KEY or Settings.NVIDIA_TEST_API_KEY
    return ""


def resolve_llm_config(
    provider: str | None = None,
    model_name: str | None = None,
) -> tuple[str, str, str]:
    """
    Resolve (provider, api_key, model_name) from overrides or Settings.

    Priority when provider is unspecified: groq -> gemini -> nvidia.
    """
    requested = (provider or Settings.LLM_PROVIDER or "").strip().lower()
    if requested in PROVIDER_DEFAULT_MODELS:
        selected_provider = requested
        api_key = _get_provider_key(selected_provider)
    else:
        selected_provider = ""
        api_key = ""
        for candidate in ("groq", "gemini", "nvidia"):
            candidate_key = _get_provider_key(candidate)
            if candidate_key:
                selected_provider = candidate
                api_key = candidate_key
                break

    default_model = PROVIDER_DEFAULT_MODELS.get(selected_provider, "")
    resolved_model = model_name or Settings.LLM_MODEL or default_model
    return selected_provider, api_key, resolved_model


def create_chat_model(
    provider: str | None = None,
    model_name: str | None = None,
    temperature: float | None = None,
) -> tuple[BaseChatModel | None, dict[str, Any]]:
    """
    Instantiate a LangChain BaseChatModel for the configured provider.

    Returns:
        Tuple of (model_or_none, metadata_dict) without raising when keys
        are missing so callers can fall back gracefully.
    """
    resolved_provider, api_key, resolved_model = resolve_llm_config(provider, model_name)
    resolved_temp = Settings.LLM_TEMPERATURE if temperature is None else temperature
    meta = {
        "provider": resolved_provider or "none",
        "model": resolved_model or "none",
        "api_key": api_key,
    }
    if not resolved_provider or not api_key:
        return None, meta

    if resolved_provider == "groq":
        from langchain_groq import ChatGroq

        return (
            ChatGroq(
                model=resolved_model,
                api_key=api_key,
                temperature=resolved_temp,
            ),
            meta,
        )

    if resolved_provider == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI

        return (
            ChatGoogleGenerativeAI(
                model=resolved_model,
                google_api_key=api_key,
                temperature=resolved_temp,
            ),
            meta,
        )

    if resolved_provider == "nvidia":
        from langchain_nvidia_ai_endpoints import ChatNVIDIA

        return (
            ChatNVIDIA(
                model=resolved_model,
                nvidia_api_key=api_key,
                temperature=resolved_temp,
            ),
            meta,
        )

    return None, meta


class BaseAIAgent:
    """
    Common base class for LangChain-powered QA agents.

    Supports live LLM execution via create_agent + ToolStrategy structured
    outputs, optional injected BaseChatModel instances for offline testing,
    and deterministic fallback when no LLM key or service is available.
    """

    def __init__(
        self,
        llm: BaseChatModel | None = None,
        provider: str | None = None,
        model_name: str | None = None,
        temperature: float | None = None,
    ):
        """Initialise the agent with a configured or injected LangChain model."""
        self.logger = get_logger(self.__class__.__name__)

        if llm is not None:
            self.llm: BaseChatModel | None = llm
            self.api_key = "injected"
            self.provider = provider or getattr(llm, "_llm_type", "custom")
            self.model_name = (
                model_name
                or getattr(llm, "model_name", None)
                or getattr(llm, "model", None)
                or "custom"
            )
        else:
            self.llm, meta = create_chat_model(
                provider=provider,
                model_name=model_name,
                temperature=temperature,
            )
            self.api_key = meta["api_key"]
            self.provider = meta["provider"]
            self.model_name = meta["model"]

        self.ai_enabled = bool(self.llm is not None)

    def _build_agent(
        self,
        system_prompt: str,
        response_schema: type[SchemaT],
        tools: Sequence[Any] | None = None,
    ):
        """Construct a LangChain agent with ToolStrategy structured output."""
        if self.llm is None:
            raise RuntimeError("No LLM model is configured.")
        # ToolStrategy allows combining read-only tools with structured Pydantic output
        # across Groq, Gemini, and NVIDIA without provider JSON-mode conflicts.
        return create_agent(
            model=self.llm,
            tools=list(tools or ()),
            system_prompt=system_prompt,
            response_format=ToolStrategy(response_schema, handle_errors=True),
            name=self.__class__.__name__,
        )

    def _run_structured(
        self,
        prompt_template: ChatPromptTemplate,
        prompt_vars: dict[str, Any],
        system_prompt: str,
        response_schema: type[SchemaT],
        tools: Sequence[Any] | None = None,
    ) -> tuple[SchemaT | None, str | None]:
        """
        Execute the LangChain agent and return (parsed_model, error_message).

        Returns (None, error) if no model is configured or invocation fails,
        without logging any secret values.
        """
        if self.llm is None:
            return None, None

        try:
            agent = self._build_agent(
                system_prompt=system_prompt,
                response_schema=response_schema,
                tools=tools,
            )
            messages = prompt_template.format_messages(**prompt_vars)
            result = agent.invoke({"messages": messages})
            structured = result.get("structured_response") if isinstance(result, dict) else None

            if isinstance(structured, response_schema):
                return structured, None
            if isinstance(structured, dict):
                return response_schema.model_validate(structured), None

            # Fallback parsing if a custom/fake model answered with raw JSON text.
            raw_messages = result.get("messages", []) if isinstance(result, dict) else []
            if raw_messages:
                last_content = getattr(raw_messages[-1], "content", "")
                if isinstance(last_content, str) and last_content.strip():
                    return response_schema.model_validate_json(last_content), None

            raise ValueError("Agent response did not include structured_response.")
        except Exception as exc:  # noqa: BLE001 - intentional graceful degradation boundary
            error_msg = f"{type(exc).__name__}: {exc}"
            self.logger.warning(
                "%s falling back to offline mode (%s)",
                self.__class__.__name__,
                error_msg,
            )
            return None, error_msg

    def _meta(self, fallback_used: bool, error: str | None = None) -> dict[str, Any]:
        """Return standard agent execution metadata."""
        meta: dict[str, Any] = {
            "ai_enabled": self.ai_enabled,
            "provider": self.provider,
            "model": self.model_name,
            "fallback_used": fallback_used,
        }
        if error:
            meta["error"] = error
        return meta
