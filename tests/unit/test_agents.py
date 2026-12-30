"""
tests/unit/test_agents.py

Offline unit tests for the LangChain AI agent layer, LangGraph workflow,
restricted MCP filesystem tools, and provider fallback behavior.
"""

from types import SimpleNamespace

import pytest

from agents.base_agent import (
    PROVIDER_DEFAULT_MODELS,
    create_chat_model,
    load_prompt_text,
    resolve_llm_config,
)
from agents.failure_analyzer_agent import FailureAnalysisOutput, FailureAnalyzerAgent
from agents.generator_agent import GeneratedTestOutput, GeneratorAgent
from agents.healer_agent import HealerAgent, LocatorHealOutput
from agents.planner_agent import PlanOutput, PlannedScenario, PlannerAgent
from agents.tools import list_framework_files, read_framework_file, read_prompt_template
from agents.workflow import QAAgentOrchestrator
from config.settings import Settings
from mcp.filesystem_server import FilesystemServer
from mcp.tool_registry import ToolRegistry


def _clear_ai_settings(monkeypatch):
    """Force Settings AI credentials and provider overrides to empty strings."""
    monkeypatch.setattr(Settings, "GROQ_API_KEY", "")
    monkeypatch.setattr(Settings, "GOOGLE_GEMINI_API_KEY", "")
    monkeypatch.setattr(Settings, "NVIDIA_API_KEY", "")
    monkeypatch.setattr(Settings, "NVIDIA_TEST_API_KEY", "")
    monkeypatch.setattr(Settings, "LLM_PROVIDER", "")
    monkeypatch.setattr(Settings, "LLM_MODEL", "")


class _FakeRunnable:
    """Minimal runnable mimicking a compiled LangChain agent graph."""

    def __init__(self, payload):
        self._payload = payload

    def invoke(self, inputs):
        if isinstance(self._payload, Exception):
            raise self._payload
        return {"structured_response": self._payload, "messages": []}


class TestAgentConfigAndFallback:
    """Verify provider resolution, prompt loading, and graceful fallback."""

    def test_resolve_llm_config_without_keys(self, monkeypatch):
        _clear_ai_settings(monkeypatch)
        provider, api_key, model = resolve_llm_config()
        assert provider == ""
        assert api_key == ""
        assert model == ""

    def test_resolve_llm_config_priority_and_override(self, monkeypatch):
        _clear_ai_settings(monkeypatch)
        monkeypatch.setattr(Settings, "GOOGLE_GEMINI_API_KEY", "gem-key")
        monkeypatch.setattr(Settings, "NVIDIA_API_KEY", "nv-key")
        provider, api_key, model = resolve_llm_config()
        assert provider == "gemini"
        assert api_key == "gem-key"
        assert model == PROVIDER_DEFAULT_MODELS["gemini"]

        p2, k2, m2 = resolve_llm_config(provider="nvidia", model_name="custom/model")
        assert p2 == "nvidia"
        assert k2 == "nv-key"
        assert m2 == "custom/model"

    def test_create_chat_model_returns_none_without_keys(self, monkeypatch):
        _clear_ai_settings(monkeypatch)
        model, meta = create_chat_model()
        assert model is None
        assert meta["provider"] == "none"

    def test_load_prompt_text_reads_versioned_prompts(self):
        text = load_prompt_text("v1_test_generation.md")
        assert "V1 Test Generation" in text
        assert load_prompt_text("../.env") == ""

    def test_all_agents_fall_back_gracefully_without_keys(self, monkeypatch):
        _clear_ai_settings(monkeypatch)

        planner = PlannerAgent()
        plan = planner.plan("User login story")
        assert plan["ai_enabled"] is False
        assert plan["fallback_used"] is True
        assert len(plan["scenarios"]) == 3

        generator = GeneratorAgent()
        gen = generator.generate("Valid login scenario", test_type="api")
        assert gen["ai_enabled"] is False
        assert gen["fallback_used"] is True
        assert gen["requires_approval"] is True
        assert "BaseClient" in gen["code"]

        analyzer = FailureAnalyzerAgent()
        analysis = analyzer.analyze({"message": "Locator 'button' not found"})
        assert analysis["ai_enabled"] is False
        assert analysis["fallback_used"] is True
        assert analysis["category"] == "Locator issue"

        healer = HealerAgent()
        heal = healer.suggest_locator('input[id="old"]', '<input name="username">')
        assert heal["ai_enabled"] is False
        assert heal["fallback_used"] is True
        assert heal["original_locator"] == 'input[id="old"]'
        assert heal["requires_approval"] is True


class TestLangChainAgentsExecution:
    """Verify structured LangChain agent outputs and error handling."""

    def test_planner_agent_uses_structured_output(self, monkeypatch):
        expected = PlanOutput(
            scenarios=[
                PlannedScenario(
                    name="test_valid_login",
                    scenario_type="positive",
                    layer="ui",
                    description="Log in with valid credentials",
                    expected_result="Dashboard is loaded",
                )
            ],
            coverage=["ui"],
            missing_coverage=["Lockout after repeated failed attempts"],
        )
        agent = PlannerAgent(llm=SimpleNamespace(_llm_type="fake", model="fake-1"))
        monkeypatch.setattr(agent, "_build_agent", lambda **kwargs: _FakeRunnable(expected))

        result = agent.plan("As a user, I want to log in.")
        assert result["ai_enabled"] is True
        assert result["fallback_used"] is False
        assert result["scenarios"][0]["name"] == "test_valid_login"
        assert result["coverage"] == ["ui"]

    def test_generator_agent_enforces_approval_flag(self, monkeypatch):
        expected = GeneratedTestOutput(
            test_name="test_login_success",
            test_type="ui",
            target_file_suggestion="tests/ui/test_login.py",
            imports_used=["pages.login_page.LoginPage"],
            code="def test_login_success(page):\n    pass\n",
        )
        agent = GeneratorAgent(llm=SimpleNamespace(_llm_type="fake", model="fake-1"))
        monkeypatch.setattr(agent, "_build_agent", lambda **kwargs: _FakeRunnable(expected))

        result = agent.generate({"name": "test_login_success", "layer": "ui"})
        assert result["fallback_used"] is False
        assert result["requires_approval"] is True
        assert result["test_name"] == "test_login_success"

    def test_failure_analyzer_handles_runtime_error_with_fallback(self, monkeypatch):
        agent = FailureAnalyzerAgent(llm=SimpleNamespace(_llm_type="fake", model="fake-1"))
        monkeypatch.setattr(
            agent,
            "_build_agent",
            lambda **kwargs: _FakeRunnable(RuntimeError("Simulated timeout")),
        )

        result = agent.analyze({"message": "getaddrinfo ENOTFOUND reqres.in"})
        assert result["fallback_used"] is True
        assert result["category"] == "Environment issue"
        assert "RuntimeError" in result["error"]

    def test_healer_agent_preserves_original_and_approval(self, monkeypatch):
        expected = LocatorHealOutput(
            suggested_locator="page.get_by_label('Username')",
            locator_strategy="label-based",
            reason="Placeholder attribute was removed in the new form.",
            proposed_patch="- input[placeholder='Username']\n+ page.get_by_label('Username')",
        )
        agent = HealerAgent(llm=SimpleNamespace(_llm_type="fake", model="fake-1"))
        monkeypatch.setattr(agent, "_build_agent", lambda **kwargs: _FakeRunnable(expected))

        result = agent.suggest_locator(
            'input[placeholder="Username"]',
            "<label>Username</label><input />",
        )
        assert result["fallback_used"] is False
        assert result["original_locator"] == 'input[placeholder="Username"]'
        assert result["suggested_locator"] == "page.get_by_label('Username')"
        assert result["requires_approval"] is True


class TestOrchestratorAndRestrictedTools:
    """Verify LangGraph routing and least-privilege MCP/LangChain tools."""

    def test_orchestrator_generate_and_analyze_routing(self, monkeypatch):
        _clear_ai_settings(monkeypatch)
        orchestrator = QAAgentOrchestrator()

        gen_state = orchestrator.run({"mode": "generate", "user_story": "Login workflow"})
        assert "plan_result" in gen_state
        assert "generation_result" in gen_state

        heal_state = orchestrator.run(
            {
                "mode": "analyze",
                "failure": {"message": "Locator 'button[type=submit]' not found"},
                "old_locator": "button[type=submit]",
                "page_html": "<button>Login</button>",
            }
        )
        assert heal_state["analysis_result"]["category"] == "Locator issue"
        assert "heal_result" in heal_state

        env_state = orchestrator.run(
            {
                "mode": "analyze",
                "failure": {"message": "getaddrinfo ENOTFOUND reqres.in"},
                "old_locator": "button[type=submit]",
                "page_html": "<button>Login</button>",
            }
        )
        assert env_state["analysis_result"]["category"] == "Environment issue"
        assert "heal_result" not in env_state

    def test_filesystem_server_and_tools_block_secrets_and_traversal(self):
        fs = FilesystemServer()
        assert "pages/login_page.py" in fs.list_files("pages")
        assert "class LoginPage" in fs.read("pages/login_page.py")

        with pytest.raises(PermissionError):
            fs.read(".env")
        with pytest.raises(PermissionError):
            fs.read("../.env")
        with pytest.raises(PermissionError):
            fs.read("venv/pyvenv.cfg")

        assert "pages/login_page.py" in list_framework_files.invoke({"directory": "pages"})
        assert "class LoginPage" in read_framework_file.invoke({"relative_path": "pages/login_page.py"})
        assert "Access denied" in read_framework_file.invoke({"relative_path": ".env"})
        assert "V1 Test Generation" in read_prompt_template.invoke({"prompt_name": "v1_test_generation.md"})

    def test_tool_registry(self):
        registry = ToolRegistry()
        registry.register("sample", lambda: "ok")
        assert registry.list_tools() == ["sample"]
        assert registry.get("sample")() == "ok"
