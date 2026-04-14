from typing import Any
from core.crew_module.enhance.enhanceTypes import MethodsPerStage
from crewai_tools import BaseTool
from textwrap import dedent
from agentops import ToolEvent, record
from colorama import Fore
from colorama import init as colorama_init
"""
This tool is essentially a wrapper for the 'map_method_id_to_algorithms' function,
found in the app.py
- Perhaps organize in utils and import here
"""

class EnhanceMap(BaseTool):
    name: str = "Enhance Mapping Tool"
    description: str = dedent("""
        This tool maps method IDs 
        to their corresponding algorithms for 
        pre-processing, in-processing, and post-processing.
        Takes as input a list of ids.
    """)

    def _run(self, method_ids: list[Any]) -> list[list[set]]:
        """
        Give a JSON string containing the (method names) and the IDs.
        They will be mapped to the correct algorithms for 
        pre-processing, in-processing, and post-processing.
        Parameters:
            method_ids_json: JSON string containing the (method names) and IDs
        Returns:
            pre_processing_list: List of pre-processing algorithms
            in_processing_list: List of in-processing algorithms
            post_processing_list: List of post-processing algorithms
        """
        # print("\n\n\n===========================================\n\n\nRunning EnhanceMap Tool\n\n\n===========================================\n\n\n")

        tool_event = ToolEvent(name='enhance_map_tool', params={
            'methods_ids_json' : method_ids
        })



        pre_processing_matching = {'optimpreproc': 325,
                               'reweighing': 511,
                               'disparate_impact_remover': 434,
                               'learning_fair_representation': 50}
        in_processing_matching = {'prejudice_remover': 338,
                                'adversarial_debiasing': 220,
                                'meta_fair': 316,
                                'gerry_fair': 57}
        post_processing_matching = {'calibrated_eqodds': 297,
                                    'rejection_option_classification': 356}

        # Initialize the lists to store the matched names
        pre_processing_list = []
        in_processing_list = []
        post_processing_list = []

        # Iterate over each method and map the ids to names
        for method in method_ids:
            # print("---------------------------------")
            # print("You have reached this point for method_ids: ", method)
            method_id = int(method)
            # print("The method_id type is: ", type(method_id))
            # print("inprocessing_matching is: ", in_processing_matching)
            # print("inprocessing_matching values are: ", in_processing_matching.values())
            # # print("this is a value: ", in_processing_matching.values())
            # print("this is the second value: ", in_processing_matching.values)
            # for method_id in in_processing_matching.values():
            #     print("this is the value: ", method_id)
            #     print("this is the type: ", type(method_id))
            # # print("this is a value type: ", type(in_processing_matching.values()))
            # print("---------------------------------")
            # method_name = method.get('name')
            # if method_id =="57":
            #     print("----->Hurray")
            # if method_id == 57:
            #     print("----->Hurray2")
            if method_id is None:
                # print(1)
                raise ValueError(f"Missing 'id' for method: {method}")
                

            # Match the method ID with pre-processing, in-processing, or post-processing dictionaries
            if method_id in pre_processing_matching.values():
                # print(2)
                # Find the matching name from the pre_processing_matching dict
                matched_name = [name for name, id_val in pre_processing_matching.items() if id_val == method_id]
                pre_processing_list.extend(matched_name)
                
            elif method_id in in_processing_matching.values():
                # print(3)
                # Find the matching name from the in_processing_matching dict
                matched_name = [name for name, id_val in in_processing_matching.items() if id_val == method_id]
                in_processing_list.extend(matched_name)
                
            elif method_id in post_processing_matching.values():
                # print(4)
                # Find the matching name from the post_processing_matching dict
                matched_name = [name for name, id_val in post_processing_matching.items() if id_val == method_id]
                post_processing_list.extend(matched_name)
                

        # Return the results as sets of lists
        result = list(set(pre_processing_list)), list(set(in_processing_list)), list(set(post_processing_list))
        print("-----------------------")
        print("Enhance Map Tool: ", result)
        print("-----------------------")
        tool_event.returns = result
        record(tool_event)

        toReturn = MethodsPerStage(
            preprocessing=result[0],
            inprocessing=result[1],
            postprocessing=result[2]
        )

        # return toReturn
        return result    


# Utilities
def write_output_to_file(output: str, file_path: str):
    colorama_init(strip=False)
    with open(file_path, 'w') as f:
        f.write(output)
    
    print(f"{Fore.CYAN}- Output Written to: {Fore.RESET}{file_path}")