from __future__ import annotations

from typing import Any

from AGENTS.documentation_agent import DocumentationAgent
from AGENTS.education_agent import EducationAgent
from AGENTS.escalation_agent import EscalationAgent
from AGENTS.handoff_agent import HandoffAgent
from AGENTS.human_gatekeeper_agent import HumanGatekeeperAgent
from AGENTS.task_organizer_agent import TaskOrganizerAgent


REQUIRED_GATES = {
    "patient_identity_verified": "patient identity is not verified",
    "handoff_complete": "nursing handoff is incomplete",
    "scope_of_practice_confirmed": "scope-of-practice boundary is not confirmed",
    "medication_safeguards_complete": "medication-administration safeguards are incomplete",
    "vital_sign_review_complete": "vital-sign review is incomplete",
    "fall_risk_addressed": "fall-risk safeguards are incomplete",
    "pressure_injury_risk_addressed": "pressure-injury safeguards are incomplete",
    "infection_control_complete": "infection-control requirements are incomplete",
    "care_plan_current": "care plan is not current",
    "documentation_complete": "required nursing documentation is incomplete",
    "privacy_controls": "privacy controls are incomplete",
    "escalation_path_ready": "clinical escalation path is not ready",
}


def _specialists(context: dict[str, Any]) -> dict[str, Any]:
    agents = [
        TaskOrganizerAgent(),
        HandoffAgent(),
        DocumentationAgent(),
        EducationAgent(),
        EscalationAgent(),
        HumanGatekeeperAgent(),
    ]
    return {agent.name: agent.run(context) for agent in agents}


def evaluate_workflow(context: dict[str, Any]) -> dict[str, Any]:
    blockers = [
        message
        for gate, message in REQUIRED_GATES.items()
        if not context.get(gate, False)
    ]
    if context.get("critical_red_flags"):
        blockers.append(
            "critical patient red flags require immediate qualified clinical escalation"
        )
    if context.get("medication_change_requested"):
        blockers.append("autonomous medication changes are outside this workflow")
    if context.get("diagnosis_requested"):
        blockers.append("autonomous diagnosis is outside this workflow")
    if context.get("unresolved_conflicts"):
        blockers.append("unresolved care-team conflicts remain")
    if context.get("unresolved_questions"):
        blockers.append("unresolved nursing or clinical questions remain")
    if context.get("human_approval") is not True:
        blockers.append("authorized qualified human oversight is required")
    return {
        "status": "READY_FOR_AUTHORIZED_NURSING_WORKFLOW" if not blockers else "BLOCKED",
        "blockers": blockers,
        "human_approval_required": True,
        "autonomous_clinical_authority": False,
        "notes": (
            "This system supports nursing workflow organization, documentation, "
            "education, and escalation. It does not diagnose, prescribe, independently "
            "administer medications, or replace licensed clinical judgment."
        ),
    }


def run_workflow(context: dict[str, Any]) -> dict[str, Any]:
    return {"specialists": _specialists(context), "governance": evaluate_workflow(context)}
