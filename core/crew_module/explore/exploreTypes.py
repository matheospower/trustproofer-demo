from pydantic import BaseModel
import json
# only AcceptedMethodsWithID is not deprecated 
class AcceptedMethodsWithID(BaseModel):
    accepted_methods: list[str]
    accepted_methods_ids: list[str]
    
    
# --------------- Deprecated ---------------
    

class FillWithDescriptionOutput(BaseModel):
    method_name: str
    method_id: str
    description: str
    
class FindAllMethodsOutput(BaseModel):
    method_names: list[str]
    method_ids: list[str]
    



def readMethodsFromFile(filePath: str) -> AcceptedMethodsWithID:
    with open(filePath, 'r') as file:
        try:
            assess_result = json.load(file)
            accepted_methods = assess_result["accepted_methods"]
            accepted_methods_ids = [str(id) for id in assess_result["accepted_methods_ids"]]  # Convert IDs to strings
        except json.JSONDecodeError:
            file.seek(0)
            assess_result = file.read()
            accepted_methods = None
            accepted_methods_ids = None

    if accepted_methods and accepted_methods_ids:
        # convert to MethodDescription
        methods_obj = AcceptedMethodsWithID(
            accepted_methods=accepted_methods,
            accepted_methods_ids=accepted_methods_ids
        )
    else:
        print("The file content is not valid JSON.")
        methods_obj = None

    return methods_obj

def readMethodsFromAlt(alternativeOutput: str) -> AcceptedMethodsWithID:
    assess_result = json.loads(alternativeOutput)
    accepted_methods = assess_result["accepted_methods"]
    accepted_methods_ids = [str(id) for id in assess_result["accepted_methods_ids"]]  # Convert IDs to strings

    if accepted_methods and accepted_methods_ids:
        methods_obj = AcceptedMethodsWithID(
            accepted_methods=accepted_methods,
            accepted_methods_ids=accepted_methods_ids
        )
    else:
        print("The file content is not valid JSON.")
        methods_obj = None

    return methods_obj
