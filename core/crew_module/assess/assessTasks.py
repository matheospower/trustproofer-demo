from textwrap import dedent
from crewai import Task, Agent
from typing import List
from crewai_tools import  BaseTool


class AssessTasks:

    @staticmethod
    def summarize_cards(agent: Agent, cards: str, tools: List[BaseTool] = None,
                        prev_tasks: List[Task] = None,
                        output_file: str = None):
        if tools is None:
            tools = []
        if prev_tasks is None:
            prev_tasks = []
        return Task(
            description=dedent(
            f"""Based on the given context and cards make a summary about the use case in terms of
                AI trustworthiness. In the end write a comprehensive report about all the information that 
                needs to be taken into account while mitigating the trustworthiness risks. This can include 
                case specific considerations as well as technical information about the data and the models used.
                - Cards: {cards}
            """),
            agent=agent,
            tools=tools,
            context=prev_tasks,
            output_file=output_file,
            expected_output="""
                    \nUse case information:\n
                    - ........\n
                    - ........\n
                    \n
                    Data:
                    - .........\n
                    - ........\n
                    \n
                    Model:
                    - ......\n
                    - Metrics: ..........\n
                    \n
                    Considerations:
                    1. ......\n
                    2. ......\n
                    """,
        )


    @staticmethod
    def assess_sut(agent: Agent, summary: str, user_input: str, 
                   prev_tasks: List[Task] = None, 
                   tools: List[BaseTool] = None, 
                   output_file: str = None):
        if tools is None:
            tools = []
        return Task(
            description=dedent(
            f"""Help the user with their request. Based on their question use the available tools to assess 
                the AI System. Your main task is to assess the AI System and create a report for the user. 
                The generated report should include an analysis of the metrics with undesired results and a
                list of potential risk of the AI.  Do not make any assumptions and only rely on the information provided.
                Make sure to follow the specified format.
                - Use case summary:\n {summary}
                - User input:\n {user_input}
            """),
            agent=agent,
            tools=tools,
            cotext=prev_tasks,
            output_file=output_file,
            expected_output="""
                Underperformed Metrics::
                Metric X: *Short Description*
                Metric Y: *Short Description*
                
                Potential Risks:
                Risk 1: *Short Description*
                Risk 2: *Short Description*
            """,
        )


    