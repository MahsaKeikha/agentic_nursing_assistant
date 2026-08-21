class TaskOrganizerAgent:
    name="task_organizer"
    def run(self,c:dict)->dict:return {"tasks":c.get("tasks",[]),"organized":True}
