from core.env_module.card_impl.sut_impl import SUT
from core.crew_module.explore.exploreCrews import *
from core.env_module.assets.use_cases.use_case_classes import *
from core.crew_module.explore.exploreUtils import make_json_metrics, map_method_id_to_algorithms, write_output_to_file, copyTaskFileToOutput
import agentops, os, json
from colorama import init as colorama_init
from colorama import Fore


def explore_run(
                sut: SUT, 
                assessment_report: str, 
                sut_impl: UseCaseClass, 
                weights: list[float],
                v_values: list[float],
                phasesToRun: list[bool] = [False, False, False, False, False, False],

                default_agentops_tags: list[str] = None, 
                
                phase_1_output: str = None,
                phase_3_output: str = None,
                phase_4_output: str = None,
                phase_5_output: str = None,
                phase_6_output: str = None,

                phase1_1_crew_logs: str = None,
                phase1_3_crew_logs: str = None,
                phase4_crew_logs: str = None,
                phase5_crew_logs: str = None,
                phase6_crew_logs: str = None,

                # phase 1.1, 1.2, 1.3
                find_all_methods_task_output: str = None,
                fill_with_descriptions_dir: str = None,
                select_best_methods_task_output: str = None,
                # phase 4
                metrics_report_task_output: str = None,
                # phase 5
                simple_proposed_method_task_output: str = None,
                # phase 6
                vikor_proposed_method_task_output: str = None, 
                phase_3_metrics_path: str = None, 
                
                verbose: bool = False,
                ):
    
    colorama_init(autoreset=True, strip=False)
    


    """ Phase 1: Find relevant methods """
    if phasesToRun[0]:
        print(f"\n{Fore.CYAN}----Phase 1----")

        applicable_methods_crew_all_info, list_of_applicable_ids = find_methods_crew(
                                               summary=assessment_report, 
                                               sut=sut, 
                                               
                                               phase1_1_crew_logs = phase1_1_crew_logs, 
                                               find_all_methods_task_output = find_all_methods_task_output,
                                                
                                               fill_with_descriptions_dir = fill_with_descriptions_dir,
                                                
                                               phase1_3_crew_logs = phase1_3_crew_logs,
                                               select_best_methods_task_output  = select_best_methods_task_output,
                                               verbose = verbose
                                               )
        
        write_output_to_file(applicable_methods_crew_all_info, phase_1_output)
        
        print(f"{Fore.YELLOW}This is the output of Phase 1: ", list_of_applicable_ids)
    else:
        try:
            with open(phase_1_output, 'r') as file:
                applicable_methods_crew_all_info = json.load(file)
            list_of_applicable_ids = [int(item) for item in applicable_methods_crew_all_info[0]["method_ids"]]
        except Exception as e:
            return "Phase 1 output not found. Please run Phase 1. | Or for more details: \n", e
    
    
    """ Phase 3: Apply methods and get metrics """
    """ This phase does not contain any crew, but returns the formatted_metrics used later on."""
    if phasesToRun[2]:
        print(f"\n{Fore.CYAN}----Phase 3----")
        agentops.init(api_key = os.getenv("AGENTOPS_API_KEY"), default_tags=default_agentops_tags, auto_start_session = False, skip_auto_end_session=True)
        agentops.start_session(tags = ["Phase 3: Apply methods and get metrics"])
        
        pre_processing_list, in_processing_list, post_processing_list = map_method_id_to_algorithms(method_ids=list_of_applicable_ids)
        my_metrics = sut_impl.test_fairness_methods(pre_process_names=pre_processing_list,
                                                    in_process_names=in_processing_list,
                                                    post_process_names=post_processing_list)

        formated_metrics = make_json_metrics(my_metrics)

        write_output_to_file(json.dumps(formated_metrics), phase_3_output)
        agentops.end_session('Success')
        print(f"{Fore.YELLOW}This is the output of Phase 3:")
        print("----------------------------------------------")
        print(json.dumps(formated_metrics))
        print("----------------------------------------------")
        # print("\n\n\n-----------------Check runs correctly-----------------")
        formated_metrics = json.dumps(formated_metrics)
    # else:
    try:
        # formated_metrics = alternative_formated_metrics
        with open(phase_3_output, 'r') as file:
            formated_metrics = json.load(file)
    except:
        return "Phase 3 output not found. Please run Phase 3."
    

    """ Phase 4: Metrics Report """
    if phasesToRun[3]:
        print(f"\n{Fore.CYAN}----Phase 4----")
        # agentops.init(api_key = os.getenv("AGENTOPS_API_KEY"), default_tags=default_agentops_tags, auto_start_session = False, skip_auto_end_session=True)
        agentops.start_session(tags = ["Phase 4: Metrics Report"])
        metrics_report = metrics_report_crew(metrics=formated_metrics, 
                                             sut=sut_impl, 
                                             metrics_report_task_output=metrics_report_task_output, 
                                             phase4_crew_logs=phase4_crew_logs, 
                                             verbose=verbose)
        
        write_output_to_file(metrics_report.raw, phase_4_output)
        agentops.end_session('Success')
    else:
        # metrics_report = alternative_metrics_report
        # read report from file
        try:
            with open(phase_4_output, 'r') as file:
                metrics_report = file.read()
        except:
            return "Phase 4 output not found. Please run Phase 4."


    """ Phase 5: Simple Propose Method """
    if phasesToRun[4]:
        print(f"\n{Fore.CYAN}----Phase 5----")
        agentops.init(api_key = os.getenv("AGENTOPS_API_KEY"), default_tags=default_agentops_tags, auto_start_session = False, skip_auto_end_session=True)
        agentops.start_session(tags = ["Phase 5: Simple Propose Method"])
        simple_proposed_method = simple_propose_crew(metrics_report=metrics_report, 
                                                     sut=sut_impl, 
                                                     simple_proposed_method_task_output = simple_proposed_method_task_output, 
                                                     phase5_crew_logs=phase5_crew_logs, 
                                                     verbose = verbose)
        
        write_output_to_file(simple_proposed_method.raw, phase_5_output)
        agentops.end_session('Success')
        simple_proposed_method = simple_proposed_method.raw
    else:
        # pass
        # return "Phase 5: Run with Phase 4 to get the output."
        try:
            with open(phase_5_output, 'r') as file:
                simple_proposed_method = file.read()
        except:
            return "Phase 5 output not found. Please run Phase 5."
            
    """ Phase 6: Vikor Propose Method """
    if phasesToRun[5]:
        print(f"\n{Fore.CYAN}----Phase 6----")
        agentops.init(api_key = os.getenv("AGENTOPS_API_KEY"), default_tags=default_agentops_tags, auto_start_session = False, skip_auto_end_session=True)
        agentops.start_session(tags = ["Phase 6: Vikor Propose Method"])
        vikor_proposed_method = vikor_propose_crew(metrics_report=metrics_report, 
                                                   sut=sut_impl,
                                                   weights = weights,
                                                   v_values = v_values, 
                                                   
                                                   phase6_crew_logs=phase6_crew_logs,
                                                   vikor_proposed_method_task_output = vikor_proposed_method_task_output, 
                                                   phase_3_metrics_path = phase_3_metrics_path, 
                                                   verbose = verbose
                                                   )
        print(f"{Fore.YELLOW}----Phase 6 Output----")
        print("----------------------------------------------")
        print(vikor_proposed_method.raw)
        print("----------------------------------------------")
        write_output_to_file(vikor_proposed_method.raw, phase_6_output)
        agentops.end_session('Success')
        vikor_proposed_method = vikor_proposed_method.raw
    else:
        try:
            with open(phase_6_output, 'r') as file:
                vikor_proposed_method = file.read()
        except:
            return "Phase 6 output not found. Please run Phase 6."
        
    # pbar.update(10)
    if phasesToRun[5]:
        return vikor_proposed_method
    elif phasesToRun[4]:
        return simple_proposed_method
    elif phasesToRun[3]:
        return metrics_report
    elif phasesToRun[2]:
        return formated_metrics
    elif phasesToRun[1]:
        return list_of_applicable_ids
    elif phasesToRun[0]:
        return applicable_methods_crew_all_info
    else:
        return None


