from textwrap import dedent

from colorama import Fore
from colorama import init as colorama_init

from core.crew_module.explore.exploreTasks import *
from core.crew_module.explore.exploreAgents import *
from core.crew_module.explore.exploreTools import *
from core.env_module.card_impl.sut_impl import SUT
from core.env_module.assets.use_cases.use_case_classes import *
from crewai import Crew, Process
from core.crew_module.explore.vikorUtils import vikor_process_runner
import agentops, os
from core.crew_module.explore.exploreUtils import extract_methods_dict, extract_methods_with_descriptions, extract_final_applicable_methods

# colorama_init(autoreset=True, strip=False)
# Phase 1
def find_methods_crew(
                      summary: str, 
                      sut: SUT, 
                      
                      phase1_1_crew_logs: str = None, 
                      find_all_methods_task_output: str = None, 
                      
                      fill_with_descriptions_dir: str = None,
                      
                      phase1_3_crew_logs: str = None,
                      select_best_methods_task_output: str = None, 
                      
                      verbose: bool = False
                    ):
    
    colorama_init(autoreset=True, strip=False)
    agentops.init(api_key = os.getenv("AGENTOPS_API_KEY"), auto_start_session=False, skip_auto_end_session=True)
    
    # ---------------- Phase 1.1 -> Find all methods ----------------
    print(f"\n{Fore.CYAN}----Phase 1.1 - Find All Methods----")
    
    agentops.start_session(tags = ["Phase 1: Part 1 -> getAllMethodsFromKG"])
    # Tools
    knowledge_semantic_tool = SemanticSearch(sut_id=sut.my_id)
    method_info_tool = MethodFullInfo()
    # Agents    
    applicable_methods_finder = ExploreStep().applicable_methods_finder(verbose = verbose)
    # Task
    all_tasks = ExploreTasks()
    find_all_methods = all_tasks.find_all_methods(agent=applicable_methods_finder,
                                                  tools=[knowledge_semantic_tool],
                                                  output_file=find_all_methods_task_output)
    # Crew
    method_crew = Crew(
        agents=[applicable_methods_finder],
        tasks=[find_all_methods],
        process=Process.sequential,
        output_log_file=phase1_1_crew_logs,
        verbose=verbose
    )
    # Results
    applicable_methods_crew = method_crew.kickoff()
    CODE_find_all_methods_task_output = find_all_methods.output.raw

    # Print and Format Outputs
    print(f"\n{Fore.YELLOW}----Phase 1.1 - Outputs----")    
    methods_dict = extract_methods_dict(CODE_find_all_methods_task_output)
    print(f"This is the formated methods dict:")
    print(f"{methods_dict}")
    print("-----------------------------------")
    agentops.end_session('Success')

    # pbar.update(10)
    # ---------------- Phase 1.2 -> Add description to methods ----------------
    print(f"\n{Fore.CYAN}----Phase 1.2 - Add Description To Methods----")
    
    agentops.start_session(tags = ["Phase 1: Part 2 -> addDescriptionToMethods"])

    CODE_fill_with_description_tasks_output = []
    applicable_descriptors = []
    fill_with_description_tasks = []
    methods_with_descriptions_dict = []
    for enum, method_id in enumerate(methods_dict["method_ids"]):
        # Tools
        method_info_tool = MethodFullInfo()
        # Agents
        all_tasks = ExploreTasks()  
        # print(f"Method ID: {method_id}     -    Type: {type(method_id)}")
        applicable_descriptors.append(applicable_descriptor(method_id = method_id, verbose = verbose))
        # Tasks
        fill_with_description_tasks.append(all_tasks.fill_with_description(agent=applicable_descriptors[enum],
                                                            tools=[method_info_tool],
                                                            output_file=f"{fill_with_descriptions_dir}fill_with_descriptions_{method_id}_task_output.txt", 
                                                            summary=summary, 
                                                            method_id = method_id)
        )
        # Crew
        method_descriptions_crew = Crew(
            agents=[applicable_descriptors[enum]],
            tasks=[fill_with_description_tasks[enum]],
            process=Process.sequential,
            output_log_file=f"{fill_with_descriptions_dir}fill_with_descriptions_{method_id}_crew_logs.log",
            verbose=verbose
        )
        # Results
        fill_with_descriptions_crew_output = method_descriptions_crew.kickoff().raw
        
        CODE_fill_with_description_tasks_output.append(fill_with_descriptions_crew_output)
        methods_with_descriptions_dict.append(extract_methods_with_descriptions(fill_with_descriptions_crew_output))
        
        # Print and Format Outputs
        print(f"\n{Fore.LIGHTYELLOW_EX }---------Intermediate Result---------")
        print("---------Task Output---------")
        print(f"{CODE_fill_with_description_tasks_output[enum]}")
        # print("This is the type: ", type(CODE_fill_with_description_tasks_output[enum]))
        print("---------Formatted Output---------")
        print(methods_with_descriptions_dict[enum])
        print("--------------------")
    
    # Results and final print
    print(f"\n{Fore.LIGHTYELLOW_EX}--------------Phase 1.2 Output - All Descriptions--------------")
    all_desctiptions = ""
    for method in methods_with_descriptions_dict:
        all_desctiptions += json.dumps(method)
        all_desctiptions += "\n"
    print(all_desctiptions)
        
    agentops.end_session('Success')
    
    # pbar.update(10)
    # ---------------- Phase 1.3 -> Select best methods ----------------
    print(f"\n{Fore.CYAN}----Phase 1.3 - Select Best Methods----")
    
    agentops.start_session(tags = ["Phase 1: Part 3 -> selectBestMethods"])
    # Agent
    applicable_methods_selector = ExploreStep().applicable_methods_selector(verbose = verbose)
    # Task
    select_best_methods = all_tasks.select_best_methods(agent=applicable_methods_selector,
                                                        all_descriptions=all_desctiptions,
                                                        output_file=select_best_methods_task_output)
    # Crew 
    select_best_methods_crew = Crew(
        agents=[applicable_methods_selector],
        tasks=[select_best_methods],
        process=Process.sequential,
        output_log_file=phase1_3_crew_logs,
        verbose=verbose
    )
    # Results
    select_best_methods_crew_output = select_best_methods_crew.kickoff().raw
    formatted_applicable_methods_dict = extract_final_applicable_methods(select_best_methods_crew_output)
    applicable_ids = []
    for method in formatted_applicable_methods_dict[0]["method_ids"]:
        applicable_ids.append(int(method))

    # Print and Format Outputs
    print(f"\n{Fore.LIGHTYELLOW_EX}--------------Phase 1.3 Output - Applicable Methods Final--------------")
    print("----------------------------------------------")
    print(f"This is a task output:  \n{select_best_methods_crew_output}")
    print("--------------------")
    print("This is the formatted final output: \n", formatted_applicable_methods_dict)
    print("--------------------")
    print("These are the applicable ids: \n", applicable_ids)
    print("----------------------------------------------")
    agentops.end_session('Success')
    # pbar.update(10)
    # returns string and list of integers 
    return json.dumps(formatted_applicable_methods_dict), applicable_ids


# Phase 4
def metrics_report_crew(metrics: str, 
                        sut: UseCaseClass, 
                        
                        phase4_crew_logs: str = None,
                        metrics_report_task_output: str = None, 
                        verbose: bool = False
                        ):
    # Params
    metric_definitions = sut.metric_threshold

    # Agents
    metric_evaluator = ExploreStep.base_metric_reviewer(verbose = verbose)
    # Task
    all_tasks = ExploreTasks()
    metrics_report_task = all_tasks.metrics_report(metric_evaluator, 
                                                   metric_definitions=metric_definitions, 
                                                   case_metrics=metrics, 
                                                   tools=[], 
                                                   output_file=metrics_report_task_output)

    metrics_report_crew_2 = Crew(
        agents=[metric_evaluator],
        tasks=[metrics_report_task],
        process=Process.sequential,
        output_log_file=phase4_crew_logs, 
        verbose = verbose
    )
    
    metrics_report = metrics_report_crew_2.kickoff()
    return metrics_report


# Phase 5
def simple_propose_crew(metrics_report: str, 
                        sut: UseCaseClass,
                        
                        phase5_crew_logs: str = None,
                        simple_proposed_method_task_output: str = None, 
                        verbose: bool = False
                        ):

    # Params
    metric_definitions = sut.metric_threshold

    # Agents
    method_proposer = KnowledgeWorkers().base_method_proposer(verbose = verbose)

    # Task
    all_tasks = ExploreTasks()
    propose_method_task = all_tasks.propose_metrics(method_proposer, 
                                                    metric_definitions=metric_definitions,
                                                    metrics_report=metrics_report, 
                                                    tools=[], 
                                                    output_file=simple_proposed_method_task_output)
    method_propose_crew = Crew(
        agents=[method_proposer],
        tasks=[propose_method_task],
        process=Process.sequential,
        output_log_file=phase5_crew_logs, 
        verbose = verbose
    )

    proposed_method = method_propose_crew.kickoff()

    return proposed_method


# Phase 6
def vikor_propose_crew(metrics_report: str, 
                       sut: UseCaseClass, 
                       weights: list[float],
                       v_values: list[float],
                       
                       phase6_crew_logs: str = None,
                       vikor_proposed_method_task_output: str = None, 
                       phase_3_metrics_path: str = None, 
                       
                       verbose: bool = False
                       ):

    # Format the report to include the vikor output
    # Add emphasis if needed.
    vikor_prompt_combined = dedent("""
        Apart from the metrics, we also need to consider the following assessment done 
        by the VIKOR method. The VIKOR method is a multi-criteria decision-making method,
        often used in such scenarios. Give extra importance to the VIKOR assessment.
        Always take it into considerations and if you dont choose the provided Vikor output, justify it.
        In the following, you will find the VIKOR assessment, the method proposed will be the only method seen:
    """)

    vikor_prompt_without_error = dedent("""
        Below you will find the VIKOR assessment, the method proposed will be the only method seen. 
        ALWAYS return this method to the user. 
        Use the above metrics to justify the decision and give a descriptive proposal to the user.
        The proposal must essentially be the VIKOR assessment.
    """)
    vikor_prompt = dedent("""
        Below you will find the VIKOR assessment, the method proposed will be the only method seen. 
        ALWAYS return this method to the user. 
        Use the above metrics to justify the decision and give a descriptive proposal to the user.
        The proposal must essentially be the VIKOR assessment.
        
        In case the below method says there is an error, then and only then, use the metrics report to propose a method.
    """)
    vikor_proposal = vikor_process_runner(weights = weights, 
                                          v_values = v_values, 
                                          phase_3_metrics_path = phase_3_metrics_path)
    
    report_and_vikor = dedent(f"""Metrics Report: {metrics_report}\n{vikor_prompt}\nVikor Proposal:{vikor_proposal}""")
    
    # Params
    metric_definitions = sut.metric_threshold

    # Agents
    method_proposer = KnowledgeWorkers().base_method_proposer(verbose = verbose)

    # Task
    all_tasks = ExploreTasks()
    propose_method_task = all_tasks.propose_metrics(method_proposer, 
                                                    metric_definitions=metric_definitions,
                                                    metrics_report=report_and_vikor, 
                                                    tools=[], 
                                                    output_file=vikor_proposed_method_task_output)
    method_propose_crew = Crew(
        agents=[method_proposer],
        tasks=[propose_method_task],
        process=Process.sequential,
        output_log_file=phase6_crew_logs, 
        verbose = verbose
    )

    proposed_method_with_vikor = method_propose_crew.kickoff()

    return proposed_method_with_vikor