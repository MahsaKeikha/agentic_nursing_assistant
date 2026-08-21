class EducationAgent:
    name="education"
    def run(self,c:dict)->dict:return {"education_topics":c.get("education_topics",[]),"review_required":True}
