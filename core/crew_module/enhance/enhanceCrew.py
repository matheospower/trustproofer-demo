from crewai import Crew, Process
from core.crew_module.enhance.enhanceTasks import EnhanceTasks
from core.crew_module.enhance.enhanceAgents import EnhanceStep
from core.crew_module.enhance.enhanceTools import EnhanceMap


def prefered_methods_crew(method_proposal: str, 
                          methods_json: str, 
                          find_id_task_output: str = None, 
                          find_names_by_id_task_output: str = None, 
                          enhance_crew_logs: str = None,
                          verbose: bool = False):
    
    # Agents
    enhance_assistant = EnhanceStep().enhance_assistant(verbose=verbose)

    # Tools
    enhance_map_tool = EnhanceMap()

    # Tasks
    all_tasks = EnhanceTasks()
    find_id_task = all_tasks.find_id_task(
        agent=enhance_assistant,
        method_proposal=method_proposal,
        methods_json=methods_json,
        output_file=find_id_task_output
    )

    find_names_by_id_task = all_tasks.find_names_by_id_task(
        agent=enhance_assistant,
        tools=[enhance_map_tool],
        prev_tasks=[find_id_task], 
        output_file=find_names_by_id_task_output
    )


    enhance_crew = Crew(
        agents=[enhance_assistant],
        tasks=[find_id_task, find_names_by_id_task],
        verbose=verbose,
        process=Process.sequential,
        output_log_file=enhance_crew_logs
    )

    methodLists = enhance_crew.kickoff()

    return methodLists