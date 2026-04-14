from core.crew_module.identify.identifyTasks import *
from core.crew_module.identify.identifyAgents import *
from core.crew_module.identify.identifyTools import *
from crewai import Crew, Process
import json, agentops, os
from core.crew_module.identify.identifyInputsTemplate import demoData
from dotenv import load_dotenv



"""
This function, creates a crew and runs the identify process.
This includes reading the dict_template.py file to get the data to be filled in the use case card.
It saves (upon completion) the data into a JSON file.

- Currently it does not allow for full completion of the use case cards to be used by the next step.
"""

load_dotenv()
def identifyCrew(identify_information_task_output: str = None,
                 record_information_task_output: str = None, 
                 identify_crew_logs: str = None) -> dict:
    
    agentops.init(
        api_key=os.getenv("AGENTOPS_API_KEY"), 
        skip_auto_end_session=True, 
        auto_start_session=False
    )
    agentops.start_session(tags=["Identify"])

    # Agent
    assistant_agent = IdentifyStep().base_identifier()

    # Tools
    record_tool = UseCaseRecordInformation()
    user_input = UserInput()

    # Tasks
    all_tasks = IdentifyTasks()
    identify_information = all_tasks.identify_information(
        agent=assistant_agent, 
        tools=[user_input],
        information=json.dumps(demoData, indent=3),
        output_file=identify_information_task_output
    )
    record_information = all_tasks.record_information(
        agent=assistant_agent, 
        tools=[record_tool],
        prev_tasks=[identify_information],
        output_file=record_information_task_output
    )

    crew = Crew(
        agents=[assistant_agent],
        tasks=[identify_information, record_information],
        process=Process.sequential,
        verbose=True,
        full_output=True, 
        output_log_file=identify_crew_logs    
    )

    results = crew.kickoff()
    agentops.end_session('Success')
    return results


