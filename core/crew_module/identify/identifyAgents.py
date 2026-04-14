from textwrap import dedent
from crewai import Agent
from core.config.connections_config import default_llm


class IdentifyStep:
    @staticmethod
    def base_identifier():
        return Agent(
            role='Knowledge Recorder',
            goal='Record information from the user',
            backstory=dedent("""
                    Your are helpful assistant responsible for collecting and recording information from the user.
                    At first, you will need to perform the identification task 
                    by asking the user questions using the tool provided.
                    After ALL questions are answered stop asking questions and go to the next task.
                    Having collected all information, keep the format but try to correct any grammatical or other obvious errors in the user's
                    answers. Then save it in a JSON file using the provided tool.
                """),
            tools=[],
            allow_delegation=False,
            verbose=True,
            max_iter=20,
            llm=default_llm
        )