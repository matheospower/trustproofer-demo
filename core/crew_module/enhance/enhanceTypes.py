from pydantic import BaseModel
from typing import List



class PreferedMethods(BaseModel):
    methods: List[str]
    ids: List[str]


class MethodsPerStage(BaseModel):
    preprocessing: List[str]
    inprocessing: List[str]
    postprocessing: List[str]


