from core.env_module.assets.use_cases.use_case_classes import UseCaseClass
from core.crew_module.enhance.enhanceTools import write_output_to_file
from core.crew_module.enhance.enhanceCrew import prefered_methods_crew
import agentops, os



def enhance_run(method_proposal: str, 
                methods_json: str, 
                sut_impl: UseCaseClass, 
                find_id_task_output: str = None,
                find_names_by_id_task_output: str = None,
                test_fairness_output: str = None,
                implement_fairness_output: str = None, 
                default_agentops_tags: list[str] = None,
                enhance_crew_logs: str = None,
                verbose: bool = False
            ):
    agentops.init(api_key = os.getenv("AGENTOPS_API_KEY"), 
                  auto_start_session = False,
                  skip_auto_end_session=True, 
                  default_tags=default_agentops_tags)
    
    agentops.start_session(tags=["Enhance"])
    print("----------------Enhance Inputs----------------")
    print("Method Proposal: \n", method_proposal)
    print("Methods JSON: \n", methods_json)
    print("----------------------------------------------")
    methodsPerStage = prefered_methods_crew(method_proposal, 
                                            methods_json, 
                                            find_id_task_output=find_id_task_output,
                                            find_names_by_id_task_output=find_names_by_id_task_output,
                                            enhance_crew_logs=enhance_crew_logs, 
                                            verbose = verbose
                                        ).pydantic

    agentops.end_session('Success')
    agentops.start_session(tags=["Enhance Actions"])
        
    # test_metrics = sut_impl.test_fairness_methods(pre_process_names=methodsPerStage.preprocessing,
    #                                             in_process_names=methodsPerStage.inprocessing,
    #                                             post_process_names=methodsPerStage.postprocessing, 
    #                                             verbose=False)
    
    # write_output_to_file(str(test_metrics), test_fairness_output)
    
    implement_metrics = sut_impl.implement_fairness_methods(pre_process_names=methodsPerStage.preprocessing,
                                                in_process_names=methodsPerStage.inprocessing,
                                                post_process_names=methodsPerStage.postprocessing, 
                                                verbose=False)
    
    write_output_to_file(str(implement_metrics), implement_fairness_output)
    
    agentops.end_session('Success')

    return None, implement_metrics
   


