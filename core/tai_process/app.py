import argparse
import importlib
from importlib import reload, import_module

from tqdm import tqdm
from core.config.connections_config import *
# from core.tai_process.dictionaries.adultUseCaseDictionary import useCaseParameters
from dotenv import load_dotenv
import os
from textwrap import dedent
load_dotenv()
# os.environ["USE_CASE_FOLDER"] = useCaseParameters["use_case_folder"]
# os.environ["EXAMPLE_NAME"] = useCaseParameters["use_case_name"]

from typing import Any
from core.crew_module.identify.identifyCrew import identifyCrew
from core.crew_module.assess.assess_run import assess_run
from core.crew_module.explore.explore_run import explore_run
from core.crew_module.enhance.enhance_run import enhance_run

from core.env_module.card_impl.sut_impl import SUT
from core.env_module.assets.use_cases.use_case_classes import UseCaseClass
from core.env_module.card_impl.use_case_card import UseCaseCard
from core.env_module.card_impl.data_card import DataCard
from core.env_module.card_impl.model_card import ModelCard

from colorama import Fore
from colorama import init as colorama_init
import json

oc = import_module("core.config.outputs_config")
oc = reload(oc)


colorama_init(autoreset=True, strip=False)


# Run the modules
def runAllCrews(
        use_case_card: UseCaseCard, 
        data_card: DataCard,
        model_card: ModelCard,
        adult_use_case: UseCaseClass,
        runModules: dict[str, Any],
        system_under_test: SUT,
        weights: list[float],
        v_values: list[float],
        default_agentops_tags: list[str] = None,
        
        runOnlyVikor: bool = False,
        verbose: bool = False,
):
    

    if runModules["identify"]:
        print(f"\n{Fore.GREEN}----Identify Module----")
        identify_result = identifyCrew(identify_information_task_output=oc.IDENTIFY_INFORMATION_TASK_OUTPUT,
                                    record_information_task_output=oc.RECORD_INFORMATION_TASK_OUTPUT, 
                                    identify_crew_logs = oc.IDENTIFY_CREW_LOGS,
                                )
        print(f"\n{Fore.YELLOW}Identify Module Result:\n", identify_result, "\n")



    if runModules["assess"]:
        print(f"\n{Fore.GREEN}----Assess Module----")
        assess_result = assess_run(use_case_card, 
                                data_card, 
                                model_card, 
                                adult_use_case,

                                summarize_task_output=oc.SUMMARIZE_CARDS_TASK_OUTPUT,
                                assess_sut_output=oc.FIND_METHODS_TASK_OUTPUT, 
                                assess_summarize_crew_logs=oc.ASSESS_SUMMARIZE_CREW_LOGS,
                                assess_assess_sut_crew_logs=oc.ASSESS_ASSESS_SUT_CREW_LOGS,

                                assess_final_output=oc.ASSESS_FINAL_OUTPUT,

                                default_agentops_tags=default_agentops_tags, 
                                verbose = verbose)
        print(f"\n{Fore.YELLOW}Assess Module Result:\n")
        print("----------------------------------------------")
        print(assess_result)
        print("----------------------------------------------")
    else:
        # read from FIND_METHODS_TASK_OUTPUT is not json
        with open(oc.ASSESS_FINAL_OUTPUT, 'r') as file:
            assess_result = file.read()
        # assess_result = ALTERNATIVE_ASSESSMENT_RESULT

    # pbar.update(20)

    # if runModules["explore"]:
    if runOnlyVikor:
        phase6_crew_logs = oc.RUN_ONLY_VIKOR_CREW_LOGS
        vikor_proposed_method_task_output = oc.RUN_ONLY_VIKOR_PROPOSED_METHOD_TASK_OUTPUT
        phase_3_metrics_path = oc.RUN_ONLY_VIKOR_PHASE_3_FINAL_OUTPUT
        phase_6_output = oc.RUN_ONLY_VIKOR_PHASE_6_FINAL_OUTPUT
    else:
        phase6_crew_logs = oc.PHASE6_CREW_LOGS
        vikor_proposed_method_task_output = oc.PHASE6_VIKOR_PROPOSED_METHOD_TASK_OUTPUT
        phase_3_metrics_path = oc.EXPLORE_PHASE_3_FINAL_OUTPUT
        phase_6_output = oc.EXPLORE_PHASE_6_FINAL_OUTPUT
    if True in runModules["explorePhases"]:
        print(f"\n{Fore.GREEN}----Explore Module----")
        explore_result = explore_run(
                sut = system_under_test,
                assessment_report = assess_result,
                sut_impl = adult_use_case,
                
                weights = weights,
                v_values = v_values,
                
                phasesToRun = runModules["explorePhases"],
                
                default_agentops_tags=default_agentops_tags, 
                verbose = verbose,

                phase_1_output = oc.EXPLORE_PHASE_1_FINAL_OUTPUT,
                phase_3_output = oc.EXPLORE_PHASE_3_FINAL_OUTPUT,
                phase_4_output = oc.EXPLORE_PHASE_4_FINAL_OUTPUT,
                phase_5_output = oc.EXPLORE_PHASE_5_FINAL_OUTPUT,
                phase_6_output = phase_6_output,

                phase1_1_crew_logs = oc.PHASE1_1_CREW_LOGS,
                phase1_3_crew_logs = oc.PHASE1_3_CREW_LOGS,
                phase4_crew_logs = oc.PHASE4_CREW_LOGS,
                phase5_crew_logs = oc.PHASE5_CREW_LOGS,
                phase6_crew_logs = phase6_crew_logs,
                
                # phase 1.1, 1.2, 1.3
                find_all_methods_task_output=oc.PHASE1_FIND_ALL_METHODS_TASK_OUTPUT,
                fill_with_descriptions_dir=oc.PHASE1_DESCRIPTIONS_DIR,
                select_best_methods_task_output=oc.PHASE1_SELECT_BEST_METHODS_TASK_OUTPUT,

                # phase 4
                metrics_report_task_output = oc.PHASE4_METRICS_REPORT_TASK_OUTPUT,
                # phase 5
                simple_proposed_method_task_output = oc.PHASE5_SIMPLE_PROPOSED_METHOD_TASK_OUTPUT,
                # phase 6
                vikor_proposed_method_task_output = vikor_proposed_method_task_output, 
                phase_3_metrics_path=phase_3_metrics_path,

                
            )
        print(f"\n{Fore.YELLOW}Explore Module Results:")
        print("----------------------------------------------")
        print(explore_result)
        print("----------------------------------------------")
    else:
        if runModules["assess"]:
            return
        # execution stops because T-F
        else: 
            with open(oc.EXPLORE_PHASE_6_FINAL_OUTPUT, 'r') as file:
                explore_result = file.read()
        # explore_result = ALTERNATIVE_EXPLORE_RESULT



    if runModules["enhance"]:
        # if runModules["explore"] and runModules["explorePhases"][1]:
        if True:
            with open(oc.EXPLORE_PHASE_1_FINAL_OUTPUT, 'r') as file:
                methods_ids_descriptions = json.load(file)
                methods_names_ids = dedent(f"""
                    Method Names: {methods_ids_descriptions[0]["method_names"]}
                    Method IDs:   {methods_ids_descriptions[0]["method_ids"]}
                """)
                methods_names_ids_str = str(methods_names_ids)
        else:
            methods_json = ALTERNATIVE_METHODS_JSON

        print(f"\n{Fore.GREEN}----Enhance Module----")
        _, implement_metrics = enhance_run(
                sut_impl = adult_use_case,
                method_proposal = explore_result,
                methods_json = methods_names_ids_str, 

                find_id_task_output = oc.FIND_ID_TASK_OUTPUT,
                find_names_by_id_task_output = oc.FIND_NAMES_BY_ID_TASK_OUTPUT,
                enhance_crew_logs=oc.ENHANCE_CREW_LOGS,

                test_fairness_output = oc.ENHANCE_TEST_FAIRNESS_METRICS,

                implement_fairness_output = oc.ENHANCE_FINAL_OUTPUT,

                default_agentops_tags = default_agentops_tags,
                verbose = verbose,
            )
        print(f"\n{Fore.YELLOW}Enhance Module Test Metrics:")
        print("----------------------------------------------")
        print(implement_metrics)
        print("----------------------------------------------")
    else:
        test_metrics = implement_metrics = "Use Case Enhanced and Updated"

    # pbar.update(20)

# Extract Dictionary Values
def runAllCrewsWithParameters(useCaseParameters: dict, runOnlyVikor: bool, vikorParameters: dict = None):
    
    if runOnlyVikor:
        print("Running only Vikor")
        print("Ortiginal Vikor Parameters: ", vikorParameters)
        runModules = {
            "identify": False,
            "assess": False,
            "explorePhases": [False, False, False, False, False, True],
            "enhance": False,
        }
        weights = vikorParameters["weights"]
        v_values = vikorParameters["v_values"]      
        agent_ops_tags = ["Vikor Only"]  
    else:
        runModules = {
        "identify": useCaseParameters["modules_to_run"]["identify"],
        "assess": useCaseParameters["modules_to_run"]["assess"],
        "explorePhases": useCaseParameters["modules_to_run"]["explorePhases"],
        "enhance": useCaseParameters["modules_to_run"]["enhance"],
    }
        weights = useCaseParameters["vikor"]["weights"]
        v_values = useCaseParameters["vikor"]["v_values"]
        agent_ops_tags = useCaseParameters["agentops_tags"]
        
    
    system_under_test = SUT(
        stage=useCaseParameters["system_under_test"]["stage"], 
        entities=useCaseParameters["system_under_test"]["entities"], 
        characteristics=useCaseParameters["system_under_test"]["characteristics"]
    )
    system_under_test.delete_other_sut()
    system_under_test.save_to_kg()

    runAllCrews(
        use_case_card = useCaseParameters["cards"]["use_case_card"], 
        data_card = useCaseParameters["cards"]["data_card"],
        model_card = useCaseParameters["cards"]["model_card"],
        adult_use_case = useCaseParameters["use_case"],
        runModules = runModules,
        system_under_test = system_under_test,
        weights = weights,
        v_values = v_values,
        default_agentops_tags = agent_ops_tags,
        runOnlyVikor = runOnlyVikor,
        verbose = useCaseParameters["verbose"]
    )
    

# Load the use case dictionary
def load_use_case_params(file_name: str, use_case_name_main: str, vikor_file: str, vikor_only_name: str):
    
    use_case_dictionary_module = importlib.import_module(f"core.tai_process.dictionaries.{file_name}")
    reload(use_case_dictionary_module)
    useCaseParameters = use_case_dictionary_module.useCaseParameters

    if vikor_file:
        # print("-----this is the name: ", vikor_file)
        vikor_dictionary_module = importlib.import_module(f"core.tai_process.dictionaries.{vikor_file}")
        reload(vikor_dictionary_module)
        vikorParameters = vikor_dictionary_module.vikorParameters
    else:
        vikorParameters = None
    return useCaseParameters, use_case_name_main, vikorParameters, vikor_only_name
    

if __name__ == "__main__":
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Run the Trustproofer Process.")
    parser.add_argument('--use_case_file', type=str, help="Path to the use case dictionary file.")
    parser.add_argument('--use_case_name_main', type=str, help="A name to override the dictionary name")
    parser.add_argument('--vikor_file', type=str, help="The Vikor parameters file.")
    parser.add_argument('--vikor_only_name', type=str, help="A name to override the dictionary name")

    args = parser.parse_args()
    
    useCaseParameters, use_case_name_main, vikorParameters, vikor_only_name = load_use_case_params(args.use_case_file, args.use_case_name_main, args.vikor_file, args.vikor_only_name)
    
    # Update .env parameters
    os.environ["USE_CASE_FOLDER"] = useCaseParameters["use_case_folder"]
    os.environ["EXAMPLE_NAME"] = use_case_name_main
    # Reload the outputs_config module, to update with environment variables
    
    if vikor_only_name:
        print("Variables given: ", vikor_only_name, vikorParameters)
        os.environ["VIKOR_NAME"] = vikor_only_name
        reload(oc)
        oc.make_vikor_directories()
        print(f"\n{Fore.MAGENTA}--------Running 'Vikor' for Dictionary: {use_case_name_main}--------")
        print(f"{Fore.MAGENTA}Vikor Parameters: {useCaseParameters['vikor']}")
        runAllCrewsWithParameters(useCaseParameters, runOnlyVikor=True, vikorParameters = vikorParameters)
        print(f"\n{Fore.MAGENTA}--------Finished 'Vikor' Process--------")
    else:
        reload(oc)
        oc.make_all_directories()
        print(f"\n{Fore.MAGENTA}--------Running 'Trustproofer' for Dictionary: {use_case_name_main}--------")
        runAllCrewsWithParameters(useCaseParameters, runOnlyVikor=False, vikorParameters=None)
        print(f"\n{Fore.MAGENTA}--------Finished 'Trustproofer' Process--------")       
    
    

