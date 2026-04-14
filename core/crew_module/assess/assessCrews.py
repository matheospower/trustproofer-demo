from core.crew_module.assess.assessTasks import *
from core.crew_module.assess.assessAgents import *
from core.crew_module.assess.assessTools import *
from crewai import Crew, Process
from core.env_module.assets.use_cases.cards.adult_cards import *
from core.env_module.assets.use_cases.use_case_classes import *



def summarize_use_case_crew(use_case_card: UseCaseCard, 
                            data_card: DataCard, 
                            model_card: ModelCard, 
                            use_default: bool = False,
                            summarize_task_output: str = None, 
                            assess_summarize_crew_logs: str = None,
                            verbose: bool = False) -> str:

    """ Phase 1: Generate Use case card summary """
    # Agents
    card_summarizer = TAssistants.base_summarizer(verbose = verbose)

    # Context
    case_context = f""" {use_case_card.dict()}\n {data_card.dict()}\n {model_card.dict()}
            """

    # Task
    all_tasks = AssessTasks()
    summarization_task = all_tasks.summarize_cards(agent=card_summarizer,
                                                    cards=case_context,
                                                    output_file=summarize_task_output)
    summary_crew = Crew(
        agents=[card_summarizer],
        tasks=[summarization_task],
        process=Process.sequential,
        output_log_file=assess_summarize_crew_logs,
        verbose = verbose
    )
    return summary_crew.kickoff()
            

def assess_sut(summary: str, 
               sut: UseCaseClass, 
               user_input: str, 
               use_default: bool = False,
               assess_sut_output: str = None, 
               assess_assess_sut_crew_logs: str = None,
               verbose: bool = False) -> str:
    # Tools
    assessment_tool = AssessSystem(sut=sut)

    # Agents
    method_assessor = AssessStep().base_assessor(verbose = verbose)

    # Task
    all_tasks = AssessTasks()
    find_methods_task = all_tasks.assess_sut(agent=method_assessor, 
                                             summary=summary,
                                             user_input=user_input,
                                             tools=[assessment_tool],
                                             output_file=assess_sut_output)
    method_crew = Crew(
        agents=[method_assessor],
        tasks=[find_methods_task],
        process=Process.sequential,
        output_log_file=assess_assess_sut_crew_logs,
        verbose = verbose
    )

    return method_crew.kickoff()
