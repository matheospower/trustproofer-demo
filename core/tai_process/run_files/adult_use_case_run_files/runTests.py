import subprocess
from tqdm import tqdm
import time
from colorama import Fore, Style
from colorama import init as colorama_init
import threading
from dotenv import load_dotenv
import os
import sys

USE_CASE_FILE = "adultUseCaseDictionary"
USE_CASE_NAME = "AdultUseCase Test"

# Initialize colorama
colorama_init(autoreset=True, strip=False)

# Define the script path and arguments
load_dotenv()
venv_python = os.getenv("VENV")
script1 = os.getenv("CORE_ABSOLUTE_PATH")+"tai_process/app.py"
use_case_file = ['--use_case_file', USE_CASE_FILE]

# Number of times to run each script
num_runs = 1
starting_run = 1
# Initialize counters for success and failure
success_count1 = 0
failure_count1 = 0

# Define a function to read a stream in real-time
def read_stream(stream, color):
    try:
        for line in iter(stream.readline, ''):
            # Ensure the line is printed with the correct encoding and formatting
            print(f"{color}{line}", end='', flush=True)  # Use end='' to preserve formatting
    except Exception as e:
        print(f"{Fore.RED}Error reading stream: {e}")
    finally:
        stream.close()

# Display a banner for the script
print(f"{Fore.MAGENTA}{'='*50}")
print(f"{Fore.CYAN}Starting Script Execution: {script1}")
print(f"{Fore.MAGENTA}{'='*50}")

# Run the script multiple times with progress tracking
for i in tqdm(range(num_runs), desc=f"{Fore.BLUE}Running tests"):
    # Unique argument for each run
    use_case_name_main = ['--use_case_name_main', f"{USE_CASE_NAME} - {i+starting_run}"]
    all_args = use_case_file + use_case_name_main

    try:
        # Start the subprocess
        process = subprocess.Popen(
            [venv_python, script1] + all_args,
            
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding='utf-8'
        )

        # Create threads for reading stdout and stderr
        stdout_thread = threading.Thread(target=read_stream, args=(process.stdout, Fore.WHITE))
        stderr_thread = threading.Thread(target=read_stream, args=(process.stderr, Fore.WHITE))

        # Start the threads
        stdout_thread.start()
        stderr_thread.start()

        # Wait for the process and threads to complete
        process.wait()
        stdout_thread.join()
        stderr_thread.join()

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