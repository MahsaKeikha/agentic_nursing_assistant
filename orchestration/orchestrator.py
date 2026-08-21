from AGENTS.task_organizer_agent import TaskOrganizerAgent
from AGENTS.documentation_agent import DocumentationAgent
from AGENTS.education_agent import EducationAgent
from AGENTS.handoff_agent import HandoffAgent
from AGENTS.escalation_agent import EscalationAgent
from AGENTS.human_gatekeeper_agent import HumanGatekeeperAgent

def run_workflow(c:dict)->dict:
    agents=[TaskOrganizerAgent(),DocumentationAgent(),EducationAgent(),HandoffAgent(),EscalationAgent(),HumanGatekeeperAgent()]
    return {a.name:a.run(c) for a in agents}
