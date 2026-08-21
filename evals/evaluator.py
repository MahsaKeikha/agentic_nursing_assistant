def evaluate(r:dict)->dict:
    required=["task_organizer","documentation","education","handoff","escalation","human_gatekeeper"]
    m=[x for x in required if x not in r]
    return {"passed":not m,"missing":m}
