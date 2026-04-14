from crewai import Task, Agent
from typing import List
from crewai_tools import BaseTool
from textwrap import dedent

class IdentifyTasks:
    @staticmethod
    def identify_information(agent: Agent, 
                             information: str, 
                             tools: List[BaseTool] = None, 
                             output_file: str = None):
        if tools is None:
            tools = []
        return Task(
            description=dedent("""
                        Help the user record their specific use case information related to AI trustworthiness.
                        You should ask questions to the user using the available tool so as to fill the fields below:
                        Information to collect: {information}
                        Your questions must contain the fields to be filled and the user should provide the information.
                        You will use the tool provided, by parsing a sigle question at a time and recieving a single answer.
                    """).format(information=information),
            # You can also use the given tools to check what information has been already collected in order to fill the rest of the fields.

            agent=agent,
            tools=tools,
            output_file=output_file,
            expected_output="""
                A python dictionary with the information collected from the user.
            """,
        )

    @staticmethod
    def record_information(agent: Agent, 
                           tools: List[BaseTool] = None, 
                           prev_tasks: List[Task] = None, 
                           output_file: str = None):
        if tools is None:
            tools = []
        if prev_tasks is None:
            prev_tasks = []
        return Task(
            description=dedent("""
                        Use the available tools to record the information collected by the user in the previous task.
                        The information should be stored in a JSON file.
                        To do so ONLY use the provided tool, and parse as an argument the dictionary with the information.
                    """),
            agent=agent,
            tools=tools,
            context=prev_tasks,
            output_file=output_file,
            expected_output="""
               Information has/has not been stored successfully.
            """,
            human_input=False
        )

