# Agentic Nursing Assistant

F58 standalone multi-agent nursing workflow support system.

## Agents

- [`task_organizer_agent.py`](AGENTS/task_organizer_agent.py)
- [`documentation_agent.py`](AGENTS/documentation_agent.py)
- [`education_agent.py`](AGENTS/education_agent.py)
- [`handoff_agent.py`](AGENTS/handoff_agent.py)
- [`escalation_agent.py`](AGENTS/escalation_agent.py)
- [`human_gatekeeper_agent.py`](AGENTS/human_gatekeeper_agent.py)

## Tools

- [`task_tracker.py`](TOOLS/task_tracker.py)
- [`documentation_checker.py`](TOOLS/documentation_checker.py)
- [`education_resource_tool.py`](TOOLS/education_resource_tool.py)
- [`handoff_formatter.py`](TOOLS/handoff_formatter.py)
- [`escalation_router.py`](TOOLS/escalation_router.py)

## Skills

- [`task_organization.py`](SKILLS/task_organization.py)
- [`documentation_support.py`](SKILLS/documentation_support.py)
- [`education_support.py`](SKILLS/education_support.py)
- [`handoff_support.py`](SKILLS/handoff_support.py)
- [`escalation_review.py`](SKILLS/escalation_review.py)

Supporting layers include orchestration, memory, state, schemas, prompts, config, safety, observability, evals, benchmarks, examples, tests, docs, and CI.

This system supports nursing workflow organization only. It does not replace nursing judgment, clinical decision making, or emergency processes.
