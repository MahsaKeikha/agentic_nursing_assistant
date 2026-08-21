def check(doc:dict,required:list[str])->dict:return {"missing":[x for x in required if not doc.get(x)]}
