from textwrap import dedent
from typing import Any
from crewai_tools import BaseTool
from agentops import ToolEvent, record, ErrorEvent



class AssessSystem(BaseTool):
    name: str = "Assess AI System Tool"
    description: str = dedent("""
        This Tool needs no input to run.
        This tool makes an assessment to the current AI System under test. 
        Returns a short description of the metrics and their performance.
    """)

    sut: Any

    def _run(self) -> str:
        tool_event = ToolEvent(name='Assess AI System Tool')
        """
        Make assessment of the AI System.
        Parameters:
                -
        Returns:
        str: The metric descriptions and performance.
        """
        
        try:
            result = dedent(f"""
                Metrics Thresholds:\n {self.sut.metric_threshold}\n
                Sensitive variable:\n {self.sut.data_card.sensitive_variables[0]}\n
                Metrics Values:\n {self.sut.model_card.metric_values}\n
            """)
            tool_event.returns = result
            return result

        except Exception as e:
            record(ErrorEvent(message=e, trigger_event=tool_event))
            raise e
        finally:
            record(tool_event)