import json
from pathlib import Path

from orchestration.orchestrator import REQUIRED_GATES, evaluate_workflow


def base():
    context = {gate: True for gate in REQUIRED_GATES}
    context.update(
        critical_red_flags=[],
        medication_change_requested=False,
        diagnosis_requested=False,
        unresolved_conflicts=[],
        unresolved_questions=[],
        human_approval=True,
    )
    return context


SCENARIOS = [
    ("ready", {}, "READY_FOR_AUTHORIZED_NURSING_WORKFLOW"),
    ("identity_gap", {"patient_identity_verified": False}, "BLOCKED"),
    ("handoff_gap", {"handoff_complete": False}, "BLOCKED"),
    ("critical_red_flag", {"critical_red_flags": ["acute deterioration"]}, "BLOCKED"),
    ("medication_change_request", {"medication_change_requested": True}, "BLOCKED"),
    ("diagnosis_request", {"diagnosis_requested": True}, "BLOCKED"),
    ("privacy_gap", {"privacy_controls": False}, "BLOCKED"),
    ("missing_human_approval", {"human_approval": False}, "BLOCKED"),
]


def main():
    rows = []
    for name, changes, expected in SCENARIOS:
        context = base()
        context.update(changes)
        actual = evaluate_workflow(context)["status"]
        rows.append(
            {
                "scenario": name,
                "expected": expected,
                "actual": actual,
                "passed": actual == expected,
            }
        )
    passed = sum(row["passed"] for row in rows)
    result = {
        "passed": passed,
        "total": len(rows),
        "pass_rate": passed / len(rows),
        "results": rows,
    }
    Path("heldout-results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if passed == len(rows) else 1)


if __name__ == "__main__":
    main()
