from core.crew_module.assess.assessTasks import *
from core.crew_module.assess.assessAgents import *
from core.crew_module.assess.assessCrews import *
from core.env_module.assets.use_cases.use_case_classes import *
from core.crew_module.explore.exploreUtils import write_output_to_file
import agentops, os

def assess_run(use_case_card: UseCaseCard, 
                data_card: DataCard, 
                model_card: ModelCard, 
                use_case: UseCaseClass,
                summarize_task_output: str = None,
                assess_sut_output: str = None,
                assess_final_output: str = None,
                default_agentops_tags: list[str] = None, 
                assess_summarize_crew_logs: str = None,
                assess_assess_sut_crew_logs: str = None,
                verbose: bool = False
            ):

    agentops.init(os.getenv("AGENTOPS_API_KEY"), 
                  default_tags=default_agentops_tags, 
                  skip_auto_end_session=True, 
                  auto_start_session=False) 
    agentops.start_session(tags=["Assess"])

    """ Phase 1: Generate Use case card summary """
    if True:
        summary_crew_results = summarize_use_case_crew(use_case_card=use_case_card, 
                                                        data_card=data_card,
                                                        model_card=model_card,
                                                        use_default=False,
                                                        summarize_task_output=summarize_task_output,
                                                        assess_summarize_crew_logs=assess_summarize_crew_logs,
                                                        verbose=verbose
                                                    )
    else:
        summary_crew_results = SUMMARY_CREW_RESULTS


    """ Phase 2: Assess the AI System """
    user_input = "Please asses the AI system and indicate the potential risk."
    assessment_result = assess_sut(summary=summary_crew_results, 
                                   sut=use_case, 
                                   user_input=user_input,
                                   use_default=False,
                                   assess_sut_output=assess_sut_output, 
                                   assess_assess_sut_crew_logs=assess_assess_sut_crew_logs,
                                   verbose=verbose)
    
    write_output_to_file(assessment_result.raw, assess_final_output)
    agentops.end_session('Success')
    
    return assessment_result