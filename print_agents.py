from agents.planner_agent import PlannerAgent
from agents.generator_agent import GeneratorAgent
from agents.failure_analyzer_agent import FailureAnalyzerAgent
from agents.healer_agent import HealerAgent
import json

print("=" * 60)
print(" Python Playwright Intelligent QA Framework - All Agent Outputs")
print("=" * 60)
print("AI keys configured: True (fallback mode - no live LLM call)")
print()

# 1. Planner Agent - fallback
print("-" * 60)
print("1. Planner Agent - plan(user_story)")
print("-" * 60)
planner = PlannerAgent(llm=None)
story = "As a user, I want to log in to the application with valid credentials so that I can access my dashboard."
plan_result = planner._fallback_plan(story, error=None)
print("Input user story: " + story)
print("Output:")
print("  scenarios: " + json.dumps(plan_result["scenarios"], indent=4))
print("  coverage : " + str(plan_result["coverage"]))
print("  missing_coverage: " + str(plan_result["missing_coverage"]))
print("  ai_enabled: " + str(plan_result["ai_enabled"]))
print("  provider : " + str(plan_result["provider"]))
print("  model    : " + str(plan_result["model"]))
print("  fallback : " + str(plan_result["fallback_used"]))

# 2. Generator Agent - fallback
print()
print("-" * 60)
print("2. Generator Agent - generate(scenario)")
print("-" * 60)
generator = GeneratorAgent(llm=None)
scenario = plan_result["scenarios"][0] if plan_result.get("scenarios") else "Valid login with correct username and password"
gen_result = generator._fallback_code(scenario, "ui", error=None)
print("Input scenario: " + json.dumps(scenario))
print("Output:")
print("  test_name             : " + gen_result["test_name"])
print("  test_type             : " + gen_result["test_type"])
print("  target_file_suggestion: " + gen_result["target_file_suggestion"])
print("  imports_used          : " + json.dumps(gen_result["imports_used"]))
print("  requires_approval     : " + str(gen_result["requires_approval"]))
print("  ai_enabled            : " + str(gen_result["ai_enabled"]))
print("  fallback_used         : " + str(gen_result["fallback_used"]))
print("  code:")
print(gen_result["code"])

# 3. Failure Analyzer Agent - fallback
print()
print("-" * 60)
print("3. Failure Analyzer Agent - analyze(failure)")
print("-" * 60)
analyzer = FailureAnalyzerAgent(llm=None)
failure = {
    "test": "test_valid_login",
    "message": 'Locator "input[placeholder=\\"Username\\"]" not found',
    "screenshot": "reports/screenshots/test_valid_login.png",
    "logs": "Timeout 30000ms exceeded",
}
analysis_result = analyzer._fallback_analysis(failure, error=None)
print("Input failure message: " + failure["message"])
print("Output:")
print("  category        : " + analysis_result["category"])
print("  reason          : " + analysis_result["reason"])
print("  evidence_summary: " + analysis_result["evidence_summary"])
print("  suggested_next_step: " + analysis_result["suggested_next_step"])
print("  ai_enabled      : " + str(analysis_result["ai_enabled"]))
print("  fallback_used   : " + str(analysis_result["fallback_used"]))

# 4. Healer Agent - fallback
print()
print("-" * 60)
print("4. Healer Agent - suggest_locator(old_locator, page_html)")
print("-" * 60)
healer = HealerAgent(llm=None)
old_locator = 'input[placeholder="Username"]'
page_html = '<div class="oxd-input-group"><label class="oxd-label">Username</label><input class="oxd-input oxd-input--active" autocomplete="off"></div>'
heal_result = healer._fallback_heal(old_locator, page_html, error=None)
print("Input old_locator : " + old_locator)
print("Input page_html   : " + page_html)
print("Output:")
print("  original_locator    : " + heal_result["original_locator"])
print("  suggested_locator   : " + heal_result["suggested_locator"])
print("  locator_strategy    : " + heal_result["locator_strategy"])
print("  reason              : " + heal_result["reason"])
print("  proposed_patch      : " + heal_result["proposed_patch"])
print("  requires_approval   : " + str(heal_result["requires_approval"]))
print("  ai_enabled          : " + str(heal_result["ai_enabled"]))
print("  fallback_used       : " + str(heal_result["fallback_used"]))

print()
print("=" * 60)
print(" All agent outputs printed above")
print("=" * 60)
