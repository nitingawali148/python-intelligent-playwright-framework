"""
run_agents.py

Demonstrates the LangChain QA agents and LangGraph orchestrator.

Usage:
    python run_agents.py
    python run_agents.py --provider groq
    python run_agents.py --mode generate --story "User login flow"
"""

import argparse
import json

from agents import (
    FailureAnalyzerAgent,
    GeneratorAgent,
    HealerAgent,
    PlannerAgent,
    QAAgentOrchestrator,
)
from config.settings import Settings


def print_section(title: str) -> None:
    print("\n" + "=" * 60)
    print(" " + title)
    print("=" * 60)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run LangChain QA Agents demo.")
    parser.add_argument(
        "--mode",
        choices=("all", "plan", "generate", "analyze", "heal"),
        default="all",
        help="Execution mode (default: all).",
    )
    parser.add_argument(
        "--provider",
        choices=("groq", "gemini", "nvidia"),
        default=None,
        help="Override LLM provider (defaults to Settings/auto-detect).",
    )
    parser.add_argument(
        "--model",
        default=None,
        help="Override model name for the selected provider.",
    )
    parser.add_argument(
        "--story",
        default=(
            "As a user, I want to log in to the application with valid "
            "credentials so that I can access my dashboard."
        ),
        help="User story input for Planner/Generator.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    agent_kwargs = {"provider": args.provider, "model_name": args.model}

    print_section("Python Playwright Intelligent QA Framework - LangChain Agents")
    print("AI keys configured:", Settings.has_ai_keys())

    if args.mode in ("plan", "generate", "analyze", "heal"):
        orchestrator = QAAgentOrchestrator(**agent_kwargs)
        state = {
            "mode": args.mode,
            "user_story": args.story,
            "failure": {
                "test": "test_valid_login",
                "message": "Locator 'input[placeholder=\"Username\"]' not found",
                "logs": "Timeout 30000ms exceeded",
            },
            "old_locator": 'input[placeholder="Username"]',
            "page_html": '<input name="username" placeholder="Username" class="oxd-input">',
        }
        result = orchestrator.run(state)
        print_section(f"LangGraph Workflow Result ({args.mode})")
        print(json.dumps(result, indent=2, default=str))
        return

    # 1. Planner Agent
    print_section("1. Planner Agent - plan(user_story)")
    planner = PlannerAgent(**agent_kwargs)
    plan_result = planner.plan(args.story)
    print(f"Provider / Model: {plan_result['provider']} / {plan_result['model']}")
    print(f"AI enabled: {plan_result['ai_enabled']} | Fallback: {plan_result['fallback_used']}")
    print("Scenarios:", json.dumps(plan_result["scenarios"], indent=2))
    print("Coverage :", plan_result["coverage"])

    # 2. Generator Agent
    print_section("2. Generator Agent - generate(scenario)")
    generator = GeneratorAgent(**agent_kwargs)
    scenario = (
        plan_result["scenarios"][0]
        if plan_result.get("scenarios")
        else "Valid login with correct username and password"
    )
    gen_result = generator.generate(scenario)
    print(f"Target File: {gen_result['target_file_suggestion']}")
    print(f"Requires Approval: {gen_result['requires_approval']}")
    print("Code:\n" + gen_result["code"])

    # 3. Failure Analyzer Agent
    print_section("3. Failure Analyzer Agent - analyze(failure)")
    analyzer = FailureAnalyzerAgent(**agent_kwargs)
    failure = {
        "test": "tests/ui/test_user_management.py::TestUserManagement::test_create_user_form_fields",
        "message": "Locator 'input[placeholder=\"Username\"]' not found",
        "screenshot": "reports/screenshots/test_create_user_form_fields.png",
        "logs": "Timeout 30000ms exceeded on /web/index.php/admin/saveSystemUser",
    }
    analysis_result = analyzer.analyze(failure)
    print("Category :", analysis_result["category"])
    print("Reason   :", analysis_result["reason"])
    print("Next Step:", analysis_result["suggested_next_step"])

    # 4. Healer Agent
    print_section("4. Healer Agent - suggest_locator(old_locator, page_html)")
    healer = HealerAgent(**agent_kwargs)
    old_locator = 'input[placeholder="Username"]'
    page_html = (
        '<div class="oxd-input-group"><label class="oxd-label">Username</label>'
        '<input class="oxd-input oxd-input--active" autocomplete="off"></div>'
    )
    heal_result = healer.suggest_locator(old_locator, page_html, error_message=failure["message"])
    print("Original Locator :", heal_result["original_locator"])
    print("Suggested Locator:", heal_result["suggested_locator"])
    print("Strategy         :", heal_result["locator_strategy"])
    print("Requires Approval:", heal_result["requires_approval"])
    print("Proposed Patch   :\n" + heal_result["proposed_patch"])

    print_section("All LangChain agent outputs printed above")


if __name__ == "__main__":
    main()
