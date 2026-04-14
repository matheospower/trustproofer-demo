from dotenv import load_dotenv
import os
import agentops
from core.crew_module.identify.identifyCrew import identifyCrew


load_dotenv()

def identify_run(identify_information_task_output: str = None,
                 record_information_task_output: str = None):

    


    result = identifyCrew(identify_information_task_output=identify_information_task_output,
                 record_information_task_output=record_information_task_output)

    


    return result
