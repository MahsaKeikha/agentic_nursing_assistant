class DocumentationAgent:
    name="documentation"
    def run(self,c:dict)->dict:return {"documentation":c.get("documentation",{}),"reviewed":True}
