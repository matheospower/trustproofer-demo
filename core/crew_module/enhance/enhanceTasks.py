from textwrap import dedent
from crewai import Task, Agent
from typing import List
from crewai_tools import BaseTool
from core.crew_module.enhance.enhanceTypes import MethodsPerStage, PreferedMethods


class EnhanceTasks: 
    @staticmethod
    def find_id_task(agent: Agent, method_proposal: str, methods_json: str, output_file: str = None):
        return Task(
            description=dedent(
            f"""You will recieve the method proposal and the JSON for the methods.
                From the method proposal, you need to identify the name of the method(s) proposed! 
                               
                From the method(s) you identify, only keep the proposed one, or the one that is listed first.
                
                The JSON will contain a list of method NAMES and IDs. 
                The name identified from the method proposal should be present in the JSON.
                If no name exists in the method proposal and methods are listed by order, refer to the JSON and identify the method by order.
                
                You will return a pydantic model, based on the tool output. 
                Make sure to list the proposed methods by priority.
                Also, the ID(s) should be listed in the same order as the method names.
                               
                If a method is not proposed in the Method Proposal do not include it in the output.
                
                Method Proposal:\n {method_proposal}
                JSON:\n {methods_json}
            """),
            agent=agent,
            tools=[],
            output_pydantic=PreferedMethods,
            output_file=output_file,
            expected_output="""
                The pydantic model output should be as follows:
                {
                    "methods": List[str],
                    "ids": List[str]
                }
                """,
        )
    

    @staticmethod
    def find_names_by_id_task(agent: Agent, 
                    tools: List[BaseTool] = None,
                    prev_tasks: List[Task] = None, 
                    output_file: str = None
                    ):
        if tools is None:
            tools = []
        return Task(
            description=dedent(
            """You will recieve a JSON-like string containing a method name(s) and ID(s).
                
                You always use the tool provided.
                You will parse only the ID(s) to the tool, as a list of ID(s).
                If multiple, keep the order of the IDs.
                               
                The output must ALWAYS contain the method names exactly as returned by the tool.
                NEVER use any other names in the output, than the ones returned by the tool.
            """),
            agent=agent,
            tools=tools,
            context = prev_tasks,
            output_pydantic=MethodsPerStage,
            output_file=output_file,
            # expected_output="""
            #     The result of the tool.
            # """
            expected_output = """
                The pydantic model output should be as follows:
                {
                    "preprocessing": List[str],
                    "inprocessing": List[str],
                    "postprocessing": List[str]
                }
                """
        )
    
    
                # Fill and return a pydantic model, based on tool output.  
                # The output must contain the method names as returned by the tool.
                # Do not make any assumptions and ALWAYS validate the result.