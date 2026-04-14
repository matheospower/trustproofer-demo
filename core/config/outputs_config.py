from dotenv import load_dotenv
import os, warnings


# Suppress the torch vmap warning specifically
warnings.filterwarnings(
    "ignore", 
    category=FutureWarning, 
    module="inFairness.utils.ndcg"
)

import logging
logging.getLogger("neo4j").setLevel(logging.ERROR)  # Adjust 'neo4j' logger to show only errors
logging.getLogger("inFairness").setLevel(logging.ERROR)  # Similar for 'inFairness'


# load_dotenv()

# For various warnings
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'


# Base Repository URL
# os.getenv("EXAMPLE_NAME")
# EXAMPLE_NAME = "AnotherPlaceholder"
USE_CASE_FOLDER = os.getenv("USE_CASE_FOLDER")
EXAMPLE_NAME = os.getenv("EXAMPLE_NAME")
CORE_ABSOLUTE_PATH = os.getenv("CORE_ABSOLUTE_PATH")
OUTPUTS_FOLDER_PATH = CORE_ABSOLUTE_PATH + "taskOutputs/"
EXAMPLE_OUTPUTS_FOLDER = OUTPUTS_FOLDER_PATH + USE_CASE_FOLDER +"/"+ EXAMPLE_NAME + "/"
DICTIONARIES_FOLDER = CORE_ABSOLUTE_PATH + "/tai_process/dictionaries/"


# IDENTIFY DIRECTORIES
IDENTIFY_OUTPUT_DIR = EXAMPLE_OUTPUTS_FOLDER+"identify/"
IDENTIFY_INFORMATION_TASK_OUTPUT = IDENTIFY_OUTPUT_DIR+"identify_information_task_output.json"
RECORD_INFORMATION_TASK_OUTPUT = IDENTIFY_OUTPUT_DIR+"record_information_task_output.txt"
IDENTIFY_TOOL_FINAL_OUTPUT = IDENTIFY_OUTPUT_DIR + "identify_tool_final_output.json"
IDENTIFY_CREW_LOGS = IDENTIFY_OUTPUT_DIR + "identify_crew_logs.log"


# ASSESS DIRECTORIES
ASSESS_OUTPUT_DIR = EXAMPLE_OUTPUTS_FOLDER+"assess/"
SUMMARIZE_CARDS_TASK_OUTPUT = ASSESS_OUTPUT_DIR + "summarization_task_output.txt"
FIND_METHODS_TASK_OUTPUT = ASSESS_OUTPUT_DIR + "find_methods_task_output.txt"
ASSESS_SUMMARIZE_CREW_LOGS = ASSESS_OUTPUT_DIR + "assess_summarize_crew_logs.log"
ASSESS_ASSESS_SUT_CREW_LOGS = ASSESS_OUTPUT_DIR + "assess_assess_sut_crew_logs.log"


# EXPLORE DIRECTORIES
EXPLORE_OUTPUT_DIR = EXAMPLE_OUTPUTS_FOLDER+"explore/"
PHASE1_DIR = EXPLORE_OUTPUT_DIR+"phase1/"
PHASE3_DIR = EXPLORE_OUTPUT_DIR+"phase3/"
PHASE4_DIR = EXPLORE_OUTPUT_DIR+"phase4/"
PHASE5_DIR = EXPLORE_OUTPUT_DIR+"phase5/"
PHASE6_DIR = EXPLORE_OUTPUT_DIR+"phase6/"
PHASE1_DESCRIPTIONS_DIR = PHASE1_DIR + "descriptions/"


# Phase 1 files:
PHASE1_APPLICABLE_METHODS = PHASE1_DIR + "applicable_methods.txt"
PHASE1_METHODS_TASK_OUTPUT = PHASE1_DIR + "find_methods_task_output.txt"
# PHASE1_CREW_LOGS = PHASE1_DIR + "explore_phase_1_crew_logs.log"
PHASE1_1_CREW_LOGS = PHASE1_DIR + "explore_phase_1_1_crew_logs.log"
PHASE1_3_CREW_LOGS = PHASE1_DIR + "explore_phase_1_3_crew_logs.log"


PHASE1_FIND_ALL_METHODS_TASK_OUTPUT = PHASE1_DIR + "find_all_methods_task_output.txt"
PHASE1_SELECT_BEST_METHODS_TASK_OUTPUT = PHASE1_DIR + "select_best_methods_task_output.txt"


# Phase 4 files:
PHASE4_METRICS_REPORT_TASK_OUTPUT = PHASE4_DIR + "metrics_report_task_output.txt"
PHASE4_METRICS_REPORT = PHASE4_DIR + "metrics_report.txt"
PHASE4_CREW_LOGS = PHASE4_DIR + "explore_phase_4_crew_logs.log"
# Phase 5' files:
PHASE5_SIMPLE_PROPOSED_METHOD = PHASE5_DIR + "simple_proposed_method.txt"
PHASE5_SIMPLE_PROPOSED_METHOD_TASK_OUTPUT = PHASE5_DIR + "simple_proposed_method_task_output.txt"
PHASE5_CREW_LOGS = PHASE5_DIR + "explore_phase_5_crew_logs.log"
# Phase 6' files:
PHASE6_VIKOR_PROPOSED_METHOD = PHASE6_DIR + "vikor_proposed_method.txt"
PHASE6_VIKOR_PROPOSED_METHOD_TASK_OUTPUT = PHASE6_DIR + "vikor_proposed_method_task_output.txt"
PHASE6_CREW_LOGS = PHASE6_DIR + "explore_phase_6_crew_logs.log"

# ENHANCE DIRECTORIES
ENHANCE_OUTPUT_DIR = EXAMPLE_OUTPUTS_FOLDER+"enhance/"
FIND_ID_TASK_OUTPUT = ENHANCE_OUTPUT_DIR+"find_id_task_output.json"
FIND_NAMES_BY_ID_TASK_OUTPUT = ENHANCE_OUTPUT_DIR + "find_names_by_id_task_output.json"
ENHANCE_TEST_FAIRNESS_METRICS = ENHANCE_OUTPUT_DIR + "test_fairness_metrics.txt"
ENHANCE_IMPLEMENT_FAIRNESS_METRICS = ENHANCE_OUTPUT_DIR + "implement_fairness_metrics.txt"
ENHANCE_CREW_LOGS = ENHANCE_OUTPUT_DIR + "enhance_crew_logs.log"




# FINAL OUTPUT DIRECTORIES
FINAL_OUTPUTS_DIR = EXAMPLE_OUTPUTS_FOLDER+"final_outputs/"
ASSESS_FINAL_OUTPUT = FINAL_OUTPUTS_DIR + "assess_final_output.txt"
EXPLORE_PHASE_1_FINAL_OUTPUT = FINAL_OUTPUTS_DIR + "explore_phase_1_final_output.txt"
EXPLORE_PHASE_3_FINAL_OUTPUT = FINAL_OUTPUTS_DIR + "explore_phase_3_final_output.json"
EXPLORE_PHASE_4_FINAL_OUTPUT = FINAL_OUTPUTS_DIR + "explore_phase_4_final_output.txt"
EXPLORE_PHASE_5_FINAL_OUTPUT = FINAL_OUTPUTS_DIR + "explore_phase_5_final_output.txt"
EXPLORE_PHASE_6_FINAL_OUTPUT = FINAL_OUTPUTS_DIR + "explore_phase_6_final_output.txt"
ENHANCE_FINAL_OUTPUT = FINAL_OUTPUTS_DIR + "enhance_final_output.txt"


# VIKOR DIRECTORIES
PHASE3_METRICS_FOR_VIKOR = EXPLORE_PHASE_3_FINAL_OUTPUT

# EVALUATOR FINAL OUTPUT
EVALUATOR_OUTPUT_DIR = EXAMPLE_OUTPUTS_FOLDER+"evaluator/"
EVALUATOR_FINAL_EVALUATION_TASK_OUTPUT = EVALUATOR_OUTPUT_DIR + "final_evaluation_task_output.txt"
EVALUATOR_EVALUATE_TASK_OUTPUT = EVALUATOR_OUTPUT_DIR + "evaluate_task_output.txt"
EVALUATOR_FINAL_OUTPUT = FINAL_OUTPUTS_DIR + "evaluator_final_output.txt"
EVALUATOR_CREW_LOGS = EVALUATOR_OUTPUT_DIR + "evaluator_crew_logs.log"
EVALUATOR_BASELINES_DIR = CORE_ABSOLUTE_PATH +"tai_process/evaluator/baselines/"

# VIKOR ONLY 
VIKOR_NAME = os.getenv("VIKOR_NAME")
RUN_ONLY_VIKOR_BASE_DIR = EXAMPLE_OUTPUTS_FOLDER+"VikorTests/"
RUN_ONLY_VIKOR_CREW_LOGS = RUN_ONLY_VIKOR_BASE_DIR + "crew_logs/" + VIKOR_NAME + "_crew_logs.log"
RUN_ONLY_VIKOR_PROPOSED_METHOD_TASK_OUTPUT = RUN_ONLY_VIKOR_BASE_DIR + "task_outputs/" + VIKOR_NAME + "_proposed_method_task_output.txt"
RUN_ONLY_VIKOR_PHASE_3_FINAL_OUTPUT = PHASE3_METRICS_FOR_VIKOR
RUN_ONLY_VIKOR_PHASE_6_FINAL_OUTPUT = RUN_ONLY_VIKOR_BASE_DIR + "vikor_final_outputs/" + VIKOR_NAME + "_final_output.txt"

# Create Directories if not exist
def make_all_directories(
            identify: bool = False, 
            evaluator: bool = False
        ):
    if identify:
        os.makedirs(IDENTIFY_OUTPUT_DIR, exist_ok=True)
    if evaluator:
        os.makedirs(EVALUATOR_OUTPUT_DIR, exist_ok=True)
    os.makedirs(ASSESS_OUTPUT_DIR, exist_ok=True)
    os.makedirs(EXPLORE_OUTPUT_DIR, exist_ok=True)
    os.makedirs(PHASE1_DIR, exist_ok=True)
    os.makedirs(PHASE4_DIR, exist_ok=True)
    os.makedirs(PHASE5_DIR, exist_ok=True)
    os.makedirs(PHASE6_DIR, exist_ok=True)
    os.makedirs(PHASE1_DESCRIPTIONS_DIR, exist_ok=True)
    os.makedirs(ENHANCE_OUTPUT_DIR, exist_ok=True)
    os.makedirs(FINAL_OUTPUTS_DIR, exist_ok=True)

def make_vikor_directories():
    os.makedirs(RUN_ONLY_VIKOR_BASE_DIR, exist_ok=True)
    os.makedirs(RUN_ONLY_VIKOR_BASE_DIR + "crew_logs/", exist_ok=True)
    os.makedirs(RUN_ONLY_VIKOR_BASE_DIR + "task_outputs/", exist_ok=True)
    os.makedirs(FINAL_OUTPUTS_DIR + "vikor_final_outputs/", exist_ok=True)
