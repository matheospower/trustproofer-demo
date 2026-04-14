from textwrap import dedent
from core.crew_module.explore.exploreTypes import AcceptedMethodsWithID, FillWithDescriptionOutput, FindAllMethodsOutput
from crewai import Task, Agent
from crewai_tools import BaseTool
from typing import List


class ExploreTasks:
    # Phase 1
    @staticmethod
    def find_all_methods(agent: Agent, 
                     prev_tasks: List[Task] = None, 
                     tools: List[BaseTool] = None, 
                     output_file: str = None):
        if tools is None:
            tools = []
        return Task(
            description=dedent(
            # make the following blue with ascii characters
            f"""
            Help the user make the system more fair. 
            Use the tool provided in order to retrieve all the methods that can be used with their ids.
            You should return the tool output as is.
            If the tool returns an output format it and return it.
            The lists returned must contain the values within \" characters, 
            do not use any ` or \" characters for any other purpose.
            """),
            name = "find_all_methods",
            agent=agent,
            tools=tools,
            cotext=prev_tasks,
            output_file=output_file,
            # output_pydantic=FindAllMethodsOutput,
            expected_output="""
                    method_names: list[str]
                    method_ids: list[str]
                """
                #     """
                #     descriptions: list[str]
                # """,
        )
        
            
    @staticmethod
    def fill_with_description(agent: Agent,
                                prev_tasks: List[Task] = None,
                                tools: List[BaseTool] = None,
                                output_file: str = None, 
                                summary: str = None, 
                                method_id: int = None):
        if tools is None:
            tools = []
        return Task(
            description = dedent(
            f"""
            You recieve a summary of the use case and a method id.
            For the method_id, use the tool provided to retrieve the description of the method.
            Based on that, determine if the method is appropriate for the use case.
            Then return the method name, the id and a short explanation of wether it is suitable to the use case or not.
            In the output, do not use any ` or \" characters.
            Always enclose the values in [] characters.
            Summary:\n{summary}
            Method Id:\n{method_id}
            """),
                # """
                # You recieve information from the previous stage, they will be some algorithms with their ids.
                # Your job is to use each id to fill the description of the algorithm, using the tool.
                # You will need to summarize into a sentence the description of the method, as returned by the tool.
                # Simply augment the information from the previous task with the description of the method.
                # NEVER discard the ids
                # ALWAYS use the description summaries as created in each step.
                # Always use the ids provided and do not make up your own.
                # """
            
            name=f"fill_with_description_id_{method_id}",
            agent=agent,
            tools=tools,
            cotext=prev_tasks,
            output_file=output_file,
            # output_pydantic=FillWithDescriptionOutput,
            expected_output=dedent("""
                    method_name: [str]
                    method_id: [str]
                    description: [str]
                """
            )   
    )
        
        
    @staticmethod
    def select_best_methods(agent: Agent, 
                    all_descriptions: str,
                     prev_tasks: List[Task] = None, 
                     tools: List[BaseTool] = None, 
                     output_file: str = None):
        if tools is None:
            tools = []
        return Task(
            description=dedent(
            f"""You are given a list of methods, ids and descriptions.
            In each description it should state wether the method is suitable for the use case or not.
            Your job is to select the methods that are suitable for the use case.
            You should return the method names, ids and descriptions of the selected methods.
            The lists returned must contain the values within \" characters, 
            do not use any ` or \" characters for any other purpose.
            all_descriptions\n: {all_descriptions}
            """),
            name="select_best_methods",
            agent=agent,
            tools=tools,
            cotext=prev_tasks,
            output_file=output_file,
            expected_output="""
                    method_names: list[str]
                    method_ids: list[str]
                    descriptions: list[str]               
                """,
        ) 
        
        
    @staticmethod
    def fill_with_description_old(agent: Agent,
                                prev_tasks: List[Task] = None,
                                tools: List[BaseTool] = None,
                                output_file: str = None):
        if tools is None:
            tools = []
        return Task(
            description = dedent(
                """
                Your agent gives you an id. You use the tool provided to retrieve the Full Information of the Task.
                You summarize it into a sentence. And you return the name of the method, the id and the description.
                NEVER discard the ids
                ALWAYS use the description summaries as created in each step.
                Always use the ids provided and do not make up your own.
                Remember to close the braces in the action input
                """
                # """
                # You recieve information from the previous stage, they will be some algorithms with their ids.
                # Your job is to use each id to fill the description of the algorithm, using the tool.
                # You will need to summarize into a sentence the description of the method, as returned by the tool.
                # Simply augment the information from the previous task with the description of the method.
                # NEVER discard the ids
                # ALWAYS use the description summaries as created in each step.
                # Always use the ids provided and do not make up your own.
                # """
            ),
            name="fill_with_description",
            agent=agent,
            tools=tools,
            cotext=prev_tasks,
            output_file=output_file,
            output_pydantic=FillWithDescriptionOutput,
            expected_output=dedent("""
                                    method_name: str
                                    method_id: str
                                    description: str
                                """
                                )   
            # )   """
            #         Method Name: ... , Method Id: ... , Description: ...  
            #     """
            )
        
        
    
        
        
    def find_methods(agent: Agent, 
                     user_input: str, 
                     summary: str, 
                     prev_tasks: List[Task] = None, 
                     tools: List[BaseTool] = None, 
                     output_file: str = None):
        if tools is None:
            tools = []
        return Task(
            description=dedent(
            f"""Help the user with their request. Based on their question use the available tools and other 
                agents to retrieve related  information from the knowledge graph. Your main task is
                to list ALL Trustworthiness methods related to the use case that can be applied. Generate a list 
                of ALL applicable methods and provide their NAME and ID. Do not make any assumptions and only 
                rely on the information provided.
                - System summary:\n {summary}
                - User input: {user_input}
            """),
            agent=agent,
            tools=tools,
            cotext=prev_tasks,
            output_file=output_file,
            expected_output="""
                    Applicable methods are:
                    Method X: *Short Description*
                    Method Y: *Short Description*
                """,
        )
    
    
    # Phase 2
    @staticmethod
    def find_kg_ids(agent: Agent, 
                      summary: str, 
                      prev_tasks: List[Task] = None,
                     tools: List[BaseTool] = None, 
                     output_file: str = None):
        if tools is None:
            tools = []
        return Task(
            description=dedent(
            f"""You will recieve a presentation or list of methods collected. 
                Your job is to identify the methods specified and use your tool
                to find their ids.
                In the tool output, which you only need to run once, there will be the 
                ids of all the methods. From these identify the ids of the methods
                found in the summary and return ONLY THEM.
                You will have a comprehensive output of the methods and their ids, 
                To be used by the next task.

                Here is the needed information:
                {summary}
            """),
            agent=agent,
            tools=tools,
            cotext=prev_tasks,
            output_file=output_file,
            expected_output="""
                A comprehensive output of the methods and their ids,
                as returned by the tool
                """,
        )
    @staticmethod
    def generate_pydantic(agent: Agent, 
                      summary: str = None, 
                      prev_tasks: List[Task] = None,
                     tools: List[BaseTool] = None, 
                     output_file: str = None):
        if tools is None:
            tools = []
        return Task(
            description=dedent(
            f"""You will recieve a list of methods and ids collected.
                You will form a pydantic object with that info. 
                Make sure the pydantic output is correct and validated.
                The object must contain a list of node NAMES and IDs.
                You will see below the form it must have.
            """),
            agent=agent,
            tools=tools,
            cotext=prev_tasks,
            output_pydantic=AcceptedMethodsWithID,
            output_file=output_file,
            expected_output="""
                {
                    accepted_methods: List[str],
                    accepted_methods_ids: List[str]
                }
                """,
        )

    # Phase 4 
    @staticmethod
    def metrics_report(agent: Agent, 
                       metric_definitions: str, 
                       case_metrics: str, 
                       prev_tasks: List[Task] = None,
                        tools: List[BaseTool] = None, 
                        output_file: str = None):
        if tools is None:
            tools = []
        return Task(
            description=dedent(
            f"""Based on the provided info your task is to REVIEW all the metrics and provide a comprehensive
                report about them. Use the metric descriptions to compare the metric values given and 
                highlight which method has the best performance and why. Do not make assumptions and review 
                ALWAYS use the name of the method in the review. If needed reference the names of the methods they will be in the same order
                - Metric descriptions:\n {metric_definitions}
                - System metrics per method:\n {case_metrics}
            """),
            agent=agent,
            tools=tools,
            cotext=prev_tasks,
            output_file=output_file,
            expected_output="""
                    [fill method name] has good metrics on.... but the metrics in are not that good.
                    [fill method name] has good metrics on.... but the metrics in are not that good.
                    [fill method name] has good metrics on.... but the metrics in are not that good.
                    
                    Using [fill method name] is a good idea when... Using [fill method name] is a good idea when..
                    """,
        )

    
    # Phase 5 - 6
    @staticmethod
    def propose_metrics(agent: Agent, 
                        metric_definitions: str, 
                        metrics_report: str, 
                        prev_tasks: List[Task] = None,
                       tools: List[BaseTool] = None, 
                       output_file: str = None
                       ):
        if tools is None:
            tools = []
        return Task(
            description=dedent(
            f"""Based on the provided info about the metrics propose to the user which method should be used.
                ALWAYS use the name of the method in the proposal. Never name a method as "Method A" or "Method B".
                in order to increase the trustworthiness of their system. Provide a short description why each
                method should or should not be used.
                - Metric descriptions:\n {metric_definitions}
                - Metric report:\n {metrics_report}
            """),
            agent=agent,
            tools=tools,
            cotext=prev_tasks,
            output_file=output_file,
            expected_output="""
                    I propose Method A because...
                    """,
        )
