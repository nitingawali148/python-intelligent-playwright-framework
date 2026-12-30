# agents/CLAUDE.md

Guidance for LangChain AI agents and LangGraph orchestration in `agents/` (exercised by `run_agents.py`).

## Files

- `base_agent.py` — `BaseAIAgent`, `create_chat_model()`, `resolve_llm_config()`, `load_prompt_text()`, `PROVIDER_DEFAULT_MODELS`
- `tools.py` — Read-only LangChain `@tool` helpers (`list_framework_files`, `read_framework_file`, `read_prompt_template`) backed by `mcp.filesystem_server.FilesystemServer` and `mcp.tool_registry.ToolRegistry`
- `planner_agent.py` — `PlannerAgent.plan(user_story)` returning structured `PlanOutput` (`scenarios`, `coverage`, `missing_coverage`)
- `generator_agent.py` — `GeneratorAgent.generate(scenario, test_type="ui")` returning structured `GeneratedTestOutput` (`code`, `test_name`, `test_type`, `target_file_suggestion`, `imports_used`, `requires_approval=True`)
- `failure_analyzer_agent.py` — `FailureAnalyzerAgent.analyze(failure)` returning `FailureAnalysisOutput` (`category`, `reason`, `evidence_summary`, `suggested_next_step`)
- `healer_agent.py` — `HealerAgent.suggest_locator(old_locator, page_html, error_message="")` returning `LocatorHealOutput` (`original_locator`, `suggested_locator`, `locator_strategy`, `reason`, `proposed_patch`, `requires_approval=True`)
- `workflow.py` — `QAAgentOrchestrator` compiling a LangGraph `StateGraph` across `plan`, `generate`, `analyze`, and `heal` modes
- `__init__.py` — Public package exports

## Architecture & Provider Support

- **LangChain execution**: Uses `langchain.agents.create_agent` with `ToolStrategy(schema, handle_errors=True)` and `ChatPromptTemplate`. Using `ToolStrategy` explicitly avoids Groq provider errors when combining tools with JSON-schema response modes.
- **Supported providers (`Settings`)**:
  - `groq` (`ChatGroq`, default `openai/gpt-oss-120b`)
  - `gemini` (`ChatGoogleGenerativeAI`, default `gemini-2.5-flash`)
  - `nvidia` (`ChatNVIDIA`, default `nvidia/llama-3.3-nemotron-super-49b-v1`)
  - Configurable via `Settings.LLM_PROVIDER`, `Settings.LLM_MODEL`, `Settings.LLM_TEMPERATURE` or constructor args (`llm=`, `provider=`, `model_name=`). Auto-detection priority: `groq -> gemini -> nvidia`.
- **CLI runner**: `python run_agents.py` (supports `--mode`, `--provider`, `--model`, `--story`).

## Mandatory Rules

- **Graceful offline/no-key fallback**: Every agent must instantiate and return valid fallback output when `Settings.has_ai_keys()` is `False` or an LLM call raises an error. Never expose API keys in logs.
- **Human-in-the-loop safety**: Never write files directly to `pages/` or `tests/`. Both `GeneratorAgent` and `HealerAgent` must return `requires_approval=True`.
- **Read-only tool scope**: Tools in `agents/tools.py` must stay read-only and block `.env` / path traversal via `FilesystemServer`.
- **Failure categories**: Keep `FailureAnalyzerAgent` categories aligned with `prompts/v3_failure_analysis.md` (`Application defect`, `Automation defect`, `Locator issue`, `Test data issue`, `Environment issue`, `Infrastructure issue`).
