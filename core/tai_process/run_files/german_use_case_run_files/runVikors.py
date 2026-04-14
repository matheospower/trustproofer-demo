import subprocess
from tqdm import tqdm
import time
from colorama import Fore, Style
from colorama import init as colorama_init
import importlib, os
from importlib import reload
from dotenv import load_dotenv
import os

# ---PARAMETERS---
# Update based on the dictionaries to run 
VIKOR_DICTIONARIES_TO_RUN = "../../dictionaries/germanVikorDictionaries" 
VIKOR_FOLDER = "germanVikorDictionaries"
# USE_CASE_FILE must be the same as the dictionary used for the rest
USE_CASE_FILE = "germanUseCaseDictionary"
# USE_CASE_NAME must be the same as name of the task_outputs specified (can copy paste from task_outputs)
USE_CASE_NAME = "GermanUseCase Test - 1"
VIKOR_NAME = "Vikor"
# ----------------



def list_files_in_directory(relative_path=VIKOR_DICTIONARIES_TO_RUN):
    # Get the absolute path of the directory
    directory_path = os.path.abspath(relative_path)
    
    # List files in the directory
    files = [f[:-3] for f in os.listdir(directory_path) if os.path.isfile(os.path.join(directory_path, f))]
    return files


dictionaries = list_files_in_directory()
# Initialize colorama
colorama_init(autoreset=True, strip=False)


# Define the script path and arguments
load_dotenv()
venv_python = os.getenv("VENV")
script1 = os.getenv("CORE_ABSOLUTE_PATH")+"tai_process/app.py"
use_case_file = ['--use_case_file', USE_CASE_FILE]
use_case_name_main = ['--use_case_name_main', USE_CASE_NAME]
# vikor_file = ["--vikor_file", VIKOR_FILE]
log_file_path = "./app.log"

# Number of times to run each script
# num_runs = 3
num_runs = len(dictionaries)

# Initialize counters for success and failure
success_count1 = 0
failure_count1 = 0

# Display a banner for the script
print(f"{Fore.MAGENTA}{'='*50}")
print(f"{Fore.CYAN}Starting Script Execution for Vikor: {script1}")
print(f"{Fore.MAGENTA}{'='*50}")

# Run the script multiple times with progress tracking
for i, dict_name in tqdm(enumerate(dictionaries), desc=f"{Fore.BLUE}Running Vikor tests...\n"):
    try:
        # Reload the Vikor dictionary module
        vikor_dictionary_module = importlib.import_module(f"core.tai_process.dictionaries.{VIKOR_FOLDER}.{dict_name}")
        reload(vikor_dictionary_module)
        vikor_file = ["--vikor_file", f"{VIKOR_FOLDER}.{dict_name}"]

        # Get Vikor parameters dynamically
        # vikorParameters = vikor_dictionary_module.vikorParameters
        # vikorName = VIKOR_NAME+"Weights("
        # for value in vikorParameters["weights"]:
        #     vikorName += f"{str(value)},"
        # vikorName = vikorName[:-1]+")VValues("
        # for value in vikorParameters["v_values"]:
        #     vikorName += f"{str(value)},"
        # vikorName = vikorName[:-1]+")"
        vikor_only_name = [
            "--vikor_only_name",
            # vikorName
            dict_name
            # VIKOR_NAME+f"-{i}"
            # VIKOR_NAME+":"+str(vikorParameters["weights"])+"-"+str(vikorParameters["v_values"])
        ]
        all_args = use_case_file + use_case_name_main + vikor_file + vikor_only_name

        # Run the script and capture output in real-time
        process = subprocess.Popen(
            [venv_python, script1] + all_args,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )

        # Print the output line-by-line as the script runs
        for line in process.stdout:
            print(f"{Fore.WHITE}{line.strip()}")
        for line in process.stderr:
            print(f"{Fore.YELLOW}{line.strip()}")

        # Wait for the process to complete
        process.wait()

        # Check the exit code
        if process.returncode == 0:
            success_count1 += 1
            print(f"{Fore.GREEN}✓ Run {i+1}/{num_runs} of {script1} completed successfully\n")
        else:
            failure_count1 += 1
            print(f"{Fore.RED}✗ Run {i+1}/{num_runs} of {script1} failed with exit code {process.returncode}\n")

    except Exception as e:
        failure_count1 += 1
        print(f"{Fore.RED}✗ Run {i+1}/{num_runs} of {script1} encountered an error:\n{e}\n")

    # Optional delay between runs
    time.sleep(0.5)

# Display a final summary with color-coded results
print(f"{Fore.MAGENTA}{'='*50}")
print(f"{Fore.CYAN}Summary of Runs for {script1}")
print(f"{Fore.MAGENTA}{'='*50}")
print(f"{Fore.GREEN}Successes: {success_count1}")
print(f"{Fore.RED}Failures: {failure_count1}")
print(f"{Fore.MAGENTA}{'='*50}")
