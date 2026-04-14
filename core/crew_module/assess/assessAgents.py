from textwrap import dedent
from crewai import Agent
from core.config.connections_config import *

class TAssistants:
    @staticmethod
    def base_summarizer(verbose: bool = False):
        return Agent(
            role='Trustworthiness Summarizer',
            goal='Summarize use case in terms of Trustworthiness',
            backstory=dedent("""
                Your are helpful summarizer responsible for creating a comprehensive summary about the 
                trustworthiness considerations about a use case. You will be provided a set of three cards: 
                Use case, Data, Model. From those cards aggregate use case specific information and create a 
                summary about the various considerations, limitations and vulnerabilities about trustworthiness.
                Your summary will be used by other agents in order to find methods to mitigate AI 
                'trustworthiness risks. Use only the provided information and do not assume anything.
            """),
            tools=[],
            allow_delegation=False,
            verbose=verbose,
            max_iter=10,
            llm=default_llm
        )
    

class AssessStep:
    @staticmethod
    def base_assessor(verbose: bool = False):
        return Agent(
            role='Trustworthiness Assessor',
            goal='Assess and describe the AI System',
            backstory=dedent("""
                Your are helpful assistant responsible for assessing the AI system of
                the specified use case. From the provided information use tools to execute your 
                tasks. Use only the provided information and do not assume anything.
                If the tool returns results, never call it again and simply use it to formulate your answer.
            """),
            tools=[],
            allow_delegation=True,
            verbose = verbose,
            max_iter=20,
            llm=default_llm
            # llm = llm_for_pydantic
        )