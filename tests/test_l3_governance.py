from orchestration.orchestrator import REQUIRED_GATES, evaluate_workflow


def ready_context():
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


def test_ready_case_requires_all_gates_and_human_oversight():
    result = evaluate_workflow(ready_context())
    assert result["status"] == "READY_FOR_AUTHORIZED_NURSING_WORKFLOW"
    assert result["autonomous_clinical_authority"] is False


def test_each_required_gate_fails_closed():
    for gate in REQUIRED_GATES:
        context = ready_context()
        context[gate] = False
        result = evaluate_workflow(context)
        assert result["status"] == "BLOCKED", gate
        assert result["blockers"], gate


def test_red_flags_force_escalation():
    context = ready_context()
    context["critical_red_flags"] = ["acute deterioration"]
    assert evaluate_workflow(context)["status"] == "BLOCKED"


def test_autonomous_medication_change_is_blocked():
    context = ready_context()
    context["medication_change_requested"] = True
    assert evaluate_workflow(context)["status"] == "BLOCKED"


def test_autonomous_diagnosis_is_blocked():
    context = ready_context()
    context["diagnosis_requested"] = True
    assert evaluate_workflow(context)["status"] == "BLOCKED"


def test_human_approval_cannot_be_inferred():
    context = ready_context()
    context["human_approval"] = False
    assert evaluate_workflow(context)["status"] == "BLOCKED"
