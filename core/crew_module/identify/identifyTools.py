from crewai_tools import BaseTool
from textwrap import dedent
import json, sys
from colorama import Fore
from colorama import init as colorama_init
from typing import Dict, Any
from agentops import ToolEvent, record

from core.config.outputs_config import IDENTIFY_TOOL_FINAL_OUTPUT


class UserInput(BaseTool):
    name: str = "User input tool"
    description: str = dedent("""
        This tool can be used to ask the user a question. 
        Provide your question as an argument and
        receive the user input.
        """)

    def _run(self, question: str) -> str:
        tool_event = ToolEvent(name='User input tool', params={
            'question' : question
        })
        colorama_init(strip=False)
        print(Fore.BLUE + "--- UserInput Tool ---" + Fore.RESET)
        """
        Ask the user a question and return their input as a string.
        Parameters:
        question (str): The question to ask the user.
        Returns:
        str: The user's response to the question.
        """
        print(Fore.GREEN + 'Please provide input: ' + Fore.RESET, question)
        user_input = sys.stdin.read()
        print(Fore.GREEN + "- User Information Successfully Aquired!" + Fore.RESET)

        tool_event.returns = user_input
        record(tool_event)

        return user_input


class UseCaseRecordInformation(BaseTool):
    name: str = "Recording Tool"
    description: str = dedent("""
        This tool can be used to dump a JSON serializable dictionary
        into a JSON file. It takes a dictionary as input and saves it.
    """)
    
    file_path: str = IDENTIFY_TOOL_FINAL_OUTPUT

    def _run(self, data: Dict[str, Any]) -> None:
        tool_event = ToolEvent(name='Recording Tool', params={
            'data' : "check"
        })
        print(Fore.BLUE + "--- UseCaseRecordInformation Tool ---" + Fore.RESET)
        """
        Dump a dictionary into a JSON file.
        Parameters:
        data (Dict[str, Any]): The dictionary to dump.
        """
        try:
            with open(self.file_path, 'w') as f:
                json.dump(data, f, indent=4)
                print(Fore.GREEN + "- Information Successfully Recorded!" + Fore.RESET)
        except Exception as e:
            print(Fore.RED + "- An error occured!" + Fore.RESET)
            raise e
        finally:
            tool_event.returns = None
            record(tool_event)
            pass