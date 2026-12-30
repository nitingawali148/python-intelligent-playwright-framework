"""
agents/workflow.py

LangGraph orchestration pipeline connecting PlannerAgent, GeneratorAgent,
FailureAnalyzerAgent, and HealerAgent via shared state.
"""

from typing import Any, Literal, TypedDict

from langchain_core.language_models.chat_models import BaseChatModel
from langgraph.graph import END, START, StateGraph

from agents.failure_analyzer_agent import FailureAnalyzerAgent
from agents.generator_agent import GeneratorAgent
from agents.healer_agent import HealerAgent
from agents.planner_agent import PlannerAgent


class QAWorkflowState(TypedDict, total=False):
    """Shared state passed between LangGraph agent nodes."""

    mode: Literal["plan", "generate", "analyze", "heal"]
    user_story: str
    scenario: str | dict[str, Any]
    test_type: str
    failure: dict[str, Any] | str
    old_locator: str
    page_html: str
    plan_result: dict[str, Any]
    generation_result: dict[str, Any]
    analysis_result: dict[str, Any]
    heal_result: dict[str, Any]


class QAAgentOrchestrator:
    """
    LangGraph orchestrator coordinating multi-agent QA workflows:
    - plan: PlannerAgent
    - generate: PlannerAgent -> GeneratorAgent
    - analyze: FailureAnalyzerAgent (-> HealerAgent if Locator issue and HTML provided)
    - heal: HealerAgent
    """

    def __init__(
        self,
        llm: BaseChatModel | None = None,
        provider: str | None = None,
        model_name: str | None = None,
        temperature: float | None = None,
    ):
        """Initialise all four LangChain agents and compile the LangGraph StateGraph."""
        kwargs = {
            "llm": llm,
            "provider": provider,
            "model_name": model_name,
            "temperature": temperature,
        }
        self.planner = PlannerAgent(**kwargs)
        self.generator = GeneratorAgent(**kwargs)
        self.failure_analyzer = FailureAnalyzerAgent(**kwargs)
        self.healer = HealerAgent(**kwargs)
        self.graph = self._compile_graph()

    def _route_entry(self, state: QAWorkflowState) -> str:
        """Select starting node from requested workflow mode."""
        mode = state.get("mode", "plan")
        if mode in ("plan", "generate"):
            return "planner"
        if mode == "analyze":
            return "failure_analyzer"
        if mode == "heal":
            return "healer"
        return "planner"

    def _route_after_plan(self, state: QAWorkflowState) -> str:
        """Continue from Planner to Generator only in 'generate' mode."""
        return "generator" if state.get("mode") == "generate" else END

    def _route_after_analysis(self, state: QAWorkflowState) -> str:
        """Route locator failures to Healer when locator + page_html are supplied."""
        analysis = state.get("analysis_result", {})
        if (
            analysis.get("category") == "Locator issue"
            and state.get("old_locator")
            and state.get("page_html")
        ):
            return "healer"
        return END

    def _planner_node(self, state: QAWorkflowState) -> QAWorkflowState:
        return {"plan_result": self.planner.plan(state.get("user_story", ""))}

    def _generator_node(self, state: QAWorkflowState) -> QAWorkflowState:
        scenario = state.get("scenario")
        if not scenario:
            planned = state.get("plan_result", {}).get("scenarios", [])
            scenario = planned[0] if planned else state.get("user_story", "")
        test_type = state.get("test_type", "ui")
        return {"generation_result": self.generator.generate(scenario, test_type=test_type)}

    def _failure_analyzer_node(self, state: QAWorkflowState) -> QAWorkflowState:
        return {"analysis_result": self.failure_analyzer.analyze(state.get("failure", ""))}

    def _healer_node(self, state: QAWorkflowState) -> QAWorkflowState:
        failure = state.get("failure")
        error_message = failure.get("message", "") if isinstance(failure, dict) else ""
        return {
            "heal_result": self.healer.suggest_locator(
                old_locator=state.get("old_locator", ""),
                page_html=state.get("page_html", ""),
                error_message=error_message,
            )
        }

    def _compile_graph(self):
        """Build and compile the LangGraph StateGraph."""
        builder = StateGraph(QAWorkflowState)
        builder.add_node("planner", self._planner_node)
        builder.add_node("generator", self._generator_node)
        builder.add_node("failure_analyzer", self._failure_analyzer_node)
        builder.add_node("healer", self._healer_node)

        builder.add_conditional_edges(
            START,
            self._route_entry,
            {
                "planner": "planner",
                "failure_analyzer": "failure_analyzer",
                "healer": "healer",
            },
        )
        builder.add_conditional_edges(
            "planner",
            self._route_after_plan,
            {"generator": "generator", END: END},
        )
        builder.add_edge("generator", END)
        builder.add_conditional_edges(
            "failure_analyzer",
            self._route_after_analysis,
            {"healer": "healer", END: END},
        )
        builder.add_edge("healer", END)
        return builder.compile()

    def run(self, initial_state: QAWorkflowState) -> QAWorkflowState:
        """Execute the compiled LangGraph workflow and return final state."""
        return self.graph.invoke(initial_state)
