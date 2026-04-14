from crewai import Agent
from core.config.connections_config import default_llm, llm_for_pydantic
from textwrap import dedent


class EnhanceStep:
    
    @staticmethod
    def enhance_assistant(verbose: bool = False):
        return Agent(
            role='Generic Assistant',
            goal='Your are good at executing the assigned tasks.',
            backstory=dedent("""
                Your are helpful assistant. 
                You help with any task you are assigned.
                Use only the provided information and do not assume anything.
            """),
            tools=[],
            allow_delegation=True,
            verbose=verbose,
            max_iter=20,
            # llm=default_llm
            llm = llm_for_pydantic
        )