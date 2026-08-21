class HandoffAgent:
    name="handoff"
    def run(self,c:dict)->dict:return {"handoff":c.get("handoff",{}),"structured":True}
