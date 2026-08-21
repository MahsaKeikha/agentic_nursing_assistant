from dataclasses import dataclass,field
@dataclass
class NursingContext:
    tasks:list=field(default_factory=list)
    documentation:dict=field(default_factory=dict)
    handoff:dict=field(default_factory=dict)
