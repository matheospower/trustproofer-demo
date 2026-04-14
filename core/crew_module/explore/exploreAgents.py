from textwrap import dedent
from crewai import Agent
from core.config.connections_config import *


def applicable_descriptor(method_id: int, verbose: bool = False):
        agent =  Agent(
            role=f'Applicable Descriptor - ID: {method_id}',
            goal='Add description to the method',
            backstory=dedent("""
                Your are helpful assistant responsible for finding the full info for the given id.
                You use the tool to see all the info, then see if it could be suitable for the use case.
                You will receive a summary of the use case and an id to use.
                You evaluate the method and then return as output the method name, the id and a very short description, 
                stating wether it could be right for the algorithm or not.
                """
            #     """
            #     You will have three tasks, do not skip any of them and always perform in that order:
            #     1. Find all the methods that are applicable to the use case.
            #     2. Fill the methods with the description. 
            #     Execute this task for each method. If you try and fail for a method twice, skip it.
            #     3. Select the best methods.
            #     Use only the provided information and do not assume anything.
            #     Make sure to ALWAYS give the best response for phase (3) with the data provided.
            # """
            ),
            tools=[],
            # allow_delegation=True,
            allow_delegation=False,
            max_iter=10,
            llm=llm_for_pydantic,
            verbose=verbose,
        )
        return agent

class ExploreStep:
    # phase 1
    @staticmethod
    def applicable_methods_finder(verbose: bool = False):
        agent =  Agent(
            agent_ops_agent_name = "SomeName",
            role='Applicable Method Finder',
            goal='Find applicable Trustworthiness methods',
            backstory=dedent("""
                Your are helpful assistant responsible for finding Trustworthiness methods that are applicable 
                to the specific use case. From the provided information use tools and tasks to find methods 
                that can be applied to the use case in order to increase the Trustworthiness of the System.
                Follow the task instructions to the letter.
                Do not rerun the same task twice if not ABSOLUTELY necessary.
                """
            #     """
            #     You will have three tasks, do not skip any of them and always perform in that order:
            #     1. Find all the methods that are applicable to the use case.
            #     2. Fill the methods with the description. 
            #     Execute this task for each method. If you try and fail for a method twice, skip it.
            #     3. Select the best methods.
            #     Use only the provided information and do not assume anything.
            #     Make sure to ALWAYS give the best response for phase (3) with the data provided.
            # """
            ),
            tools=[],
            # allow_delegation=True,
            allow_delegation=True,
            max_iter=40,
            # llm=default_llm,
            llm=llm_for_pydantic,
            verbose=verbose,
        )
        return agent
    
    
    
    
    @staticmethod
    def applicable_descriptor_manager(verbose: bool = False):
        agent =  Agent(
            agent_ops_agent_name = "SomeName",
            role='Applicable Descriptor Manager',
            goal='Manage the Applicable Methods Descriptors',
            backstory=dedent("""
                Your job is to make sure each agent executes their task seperately and without overlap,
                they are not related!
                Do not let them run in loops!
                Always assign the tasks to the agents and never run them yourself.
                The agents must use the tools to find the information and add it to the methods.
                """
            ),
            tools=[],
            # allow_delegation=True,
            allow_delegation=True,
            max_iter=30,
            llm=default_llm,
            verbose=verbose,
        )
        return agent
    
    @staticmethod
    def applicable_methods_selector(verbose: bool = False):
        agent =  Agent(
            role='Applicable Method Selector',
            goal='Select the applicable methods',
            backstory=dedent("""
                You receive a list of methods and their description in relation to the system.
                If the description says they can be useful, select them and include them in the output.
                The output must contain the selected methods, their ids and their description as given in context.
                """
            ),
            tools=[],
            # allow_delegation=True,
            allow_delegation=True,
            
            max_iter=40,
            llm=default_llm,
            verbose=verbose,
        )
        return agent
    
    @staticmethod
    def base_metric_reviewer(verbose: bool = False):
        return Agent(
            role='Metric Expert',
            goal='Examine and review the metrics of Trustworthiness',
            backstory='Your are helpful assistant responsible for examining and reviewing metrics of Trustworthiness. '
                      'From the provided information use the available tools to execute the requested task. Use only'
                      ' the provided information and do not assume anything.',
            tools=[],
            allow_delegation=False,
            verbose=verbose,
            max_iter=20,
            llm=default_llm
        )   
        
        
class KnowledgeWorkers:
    def knowledge_graph_expert(self, tools: list = [], verbose: bool = False):
            return Agent(
                role='Knowledge Graph Expert',
                goal='Retrieve information form knowledge graph',
                backstory=dedent("""
                    You are an expert in knowledge graphs. Based on the given instructions and context use the
                    available tools to retrieve information form the knowledge graph and answer the requested 
                    questions. the knowledge graph contains information about AI trustworthiness and methods that 
                    can be used to implement it. Try to retrieve all the relevant information and answer only based 
                    on that by summarizing everything you found.'
                """ ),
                tools=tools,
                allow_delegation=False,
                verbose=verbose,
                max_iter=10,
                llm=default_llm
            )
    

    
    @staticmethod
    def pydantic_expert(verbose: bool = False):
        return Agent(
            role='Pydantic Expert',
            goal='Generate a correct pydantic object output',
            backstory=dedent("""
                Your are helpful assistant responsible for generating a correct pydantic Object Response. 
                The object have the appropriate format and include the requested values. 
                Use only the provided information and do not assume anything.
            """),
            # tools=[NodeExistenceTool()],
            tools=[],
            allow_delegation=False,
            verbose=verbose,
            max_iter=20,
            # llm=default_llm
            llm=llm_for_pydantic
        )
    
    @staticmethod
    def KnowledgeWorkers(verbose: bool = False):
        return Agent(
            role='Metric Expert',
            goal='Examine and review the metrics of Trustworthiness',
            backstory=dedent("""
                Your are helpful assistant responsible for examining and reviewing metrics of Trustworthiness. 
                From the provided information use the available tools to execute the requested task. Use only
                the provided information and do not assume anything.
            """),
            tools=[],
            allow_delegation=False,
            verbose=verbose,
            max_iter=20,
            llm=default_llm
        )
    
    @staticmethod
    def base_method_proposer(verbose: bool = False):
        return Agent(
            role='Method Proposer',
            goal='From the metric analysis propose a method',
            backstory=dedent("""
                Your are helpful assistant responsible for proposing Trustworthiness methods to a user. From 
                the provided information propose a method to the user. Use only the provided information and
                do not assume anything.
            """),
            tools=[],
            allow_delegation=False,
            verbose=verbose,
            max_iter=20,
            llm=default_llm
        )