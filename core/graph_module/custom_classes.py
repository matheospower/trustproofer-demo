import numpy as np
from typing import List
from core.graph_module.utils.kg_functions import *


class MethodBase:

    @staticmethod
    def clear_single_string(my_list: List) -> str:
        """
        Extract a single non-NaN value from a list, and print a warning if any non-NaN values are detected.

        Args:
            my_list (List): The input list containing one or more values.

        Returns:
            str: A string representation of the first non-NaN value in the list.

        Raises:
            None

        Notes:
            - This function assumes that there is at least one non-NaN value in the input list.
            - If the input list is empty, this function returns `None`.
            - The function modifies the input list by removing the first non-NaN value and all subsequent values.
        """
        if not my_list:  # Check if the list is empty
            return None  # Or handle the empty case as you see fit

        # Pop the first element
        first_element = my_list.pop(0)

        # Check if there are any non-nan values in the rest of the list
        if any(not (isinstance(x, (int, float, complex)) and np.isnan(x)) for x in my_list):
            # print("Warning: Non-'nan' values detected in the list")
            # if any(not np.isnan(x) for x in my_list):
            print("Warning: Non-'nan' values detected in the list")

        # Return the first element
        return first_element

    @staticmethod
    def clear_multiple_string(my_list: List) -> List[str]:
        """
        Filter out NaN values from a list of strings and numeric types.

        Args:
            my_list (List): The input list containing one or more values, which may include NaN values.

        Returns:
            List[str]: A new list with all NaN values removed.

        Raises:
            None

        Notes:
            - This function uses a list comprehension to filter out any values that are NaN.
            - The resulting list will only contain non-NaN values, which may be strings or numeric types (int, float, complex).
            - If the input list is empty, this function returns an empty list.
        """
        # Use list comprehension to filter out nan values
        cleaned_list = [x for x in my_list if not (isinstance(x, (int, float, complex)) and np.isnan(x))]
        return cleaned_list

    def map_primary_to_secondary(self, primary_list, secondary_list):
        """
        Maps primary values to a list of secondary values where each primary value can correspond to multiple secondary values.
        The primary list may contain nan values which signify that the subsequent secondary values still belong to the last
        non-nan primary value seen. The function creates a dictionary where each non-nan primary value is a key, and its
        corresponding secondary values are aggregated in a list.

        Parameters:
        - primary_list (list of float): The list of primary values where nan signifies a continuation of the previous non-nan primary.
        - secondary_list (list of float): The list of secondary values corresponding to each primary value.

        Returns:
        - dict: A dictionary with non-nan primary values as keys and lists of corresponding secondary values as values.

        Notes:
        - It is assumed that both lists are of the same length and are aligned such that each element in the primary list
          corresponds to the element in the secondary list at the same index.
        - nan values in the secondary list are ignored and not included in the result.
        - If a primary value is followed only by nan values in the secondary list, it will still appear in the dictionary
          with an empty list as its value.

        Example:
        >>> primary_list = [1, np.nan, np.nan, 2, np.nan, 3, np.nan]
        >>> secondary_list = [10, 20, 30, 40, 50, 60, 70]
        >>> map_primary_to_secondary(primary_list, secondary_list)
        {1.0: [10, 20, 30], 2.0: [40, 50], 3.0: [60, 70]}
        """
        primary_secondary_map = {}
        current_primary = None  # Variable to keep track of the current primary key

        # Iterate over both lists simultaneously
        for primary, secondary in zip(primary_list, secondary_list):
            if not (isinstance(primary, (int, float)) and np.isnan(
                    primary)):  # If primary is not nan, it's a new primary key
                current_primary = primary  # Update the current primary key
                primary_secondary_map[current_primary] = []  # Initialize the list for this primary key

            # Add the secondary value to the current primary key's list if it's not nan
            if current_primary is not None and not (isinstance(secondary, (int, float)) and np.isnan(secondary)):
                primary_secondary_map[current_primary].append(secondary)

        return primary_secondary_map


class Metric:
    """
    A class to represent a performance metric.
    Args:
        name (str): The name of the metric.
        meaning (str): A brief description of what the metric measures.
        ideal_value (str): The desired value or range of values for the metric.
        threshold (str): The minimum or maximum value of the metric threshold.
        visualization (List[str]): A list of strings representing the visualization configuration for this metric.

    Raises:
        None

    Notes:
        - This class does not include any methods for computing or modifying the metric.
        - The `__repr__` method returns a string representation of the instance's attributes as a dictionary.
    """

    def __init__(self, name: str, meaning: str, ideal_value: str, threshold: str, visualization: List[str]):
        self.name = name
        if meaning is None:
            meaning = "NA"
        self.meaning = meaning
        if ideal_value is None:
            ideal_value = "NA"
        self.ideal_value = ideal_value
        if threshold is None:
            threshold = "NA"
        self.threshold = threshold
        if visualization is None:
            visualization = "NA"
        self.visualization = visualization

    def __repr__(self):
        return repr(self.__dict__)


class MethodOverview(MethodBase):
    """
    A class to represent an overview of a method.
    Args:
        method (List[str]): The name or description of the method.
        description (List[str]): A list of strings describing the method in more detail.
        additional_info (List[str]): Additional information about the method
        limitations (List[str]): Limitations of the method
        limitation_keywords (List[str]): Keywords related to the limitations of the method.
        conflicts (List[str]): Conflicts with this method.
        conflict_keywords (List[str]): Keywords related to the conflicts of the method.
        references (List[str]): References for further reading about the method, including papers, articles,books,
                                websites

    Raises:
        None

    """

    def __init__(self, method: List[str], description: List[str], additional_info: List[str], limitations: List[str],
                 limitation_keywords: List[str], conflicts: List[str], conflict_keywords: List[str],
                 references: List[str], perspective: List[str]):
        print("Method: ", method)
        self.method = self.clear_multiple_string(method)[0]
        self.description = self.clear_multiple_string(description)
        self.additional_info = self.clear_multiple_string(additional_info)
        self.limitations = self.clear_multiple_string(limitations)
        self.limitation_keywords = self.clear_multiple_string(limitation_keywords)
        self.conflicts = self.clear_multiple_string(conflicts)
        self.conflict_keywords = self.clear_multiple_string(conflict_keywords)
        self.references = self.clear_multiple_string(references)
        self.perspective = self.clear_multiple_string(perspective)

    def __repr__(self):
        return repr(self.__dict__)


class MethodLifecycle(MethodBase):
    """
    A class to represent a method throughout the proposed TAI lifecycle.

    Args:
        stage (List[str]): The main stages of the lifecycle
        detailed_stage (List[str]): The sub-processes or activities within each stage
        characteristics (List[str]): The features or properties of the method at each stage
        ai_actors (List[str]): The actors and stakeholders related
        entities (List[str]): The entities affected (e.g. data or AI models)
        lifecycle_info (List[str]): Additional information about the method's lifecycle

    Raises:
        None


    """

    def __init__(self, stage: List[str], sub_process: List[str], characteristics: List[str], ai_actors: List[str],
                 entities: List[str], additional_info: List[str]):
        self.stage = self.clear_multiple_string(stage)
        self.detailed_stage = self.clear_multiple_string(sub_process)
        self.characteristics = self.clear_multiple_string(characteristics)
        self.ai_actors = self.clear_multiple_string(ai_actors)
        self.entities = self.clear_multiple_string(entities)
        self.lifecycle_info = self.clear_multiple_string(additional_info)

    def __repr__(self):
        return repr(self.__dict__)


class MethodImplementation(MethodBase):
    """
    A class to represent a method's implementation, including its input data, processing code, output,
     and associated metrics.

    Args:
        - input_data: a list of strings representing the names or descriptions of the input data for the method
        - needed_entities: a list of strings representing the objects (entities) or concepts that the method requires to operate
        - code: a list of strings representing the source code url of the method
        - code_reference: a list of strings representing the frameworks and tools the implementation was found
        - has_code: a list of booleans indicating whether ecode was found
        - output: a list of strings representing the names or descriptions of the output data that the method produces
        - output_meaning: a list of strings explaining what each piece of output represents or signifies
        - metrics: a list of strings representing the metrics related with the method
        - ideal_value: a list of strings representing the desired values or ranges for each metric
        - metric_meaning: a list of strings explaining what each metric measures or evaluates
        - threshold: a list of strings representing the minimum or maximum acceptable values or limits for each metric
        - visualization: a list of strings representing the types or formats of graphs, charts, plots, or diagrams that can illustrate the metric results
        - updates: a list of strings representing any changes or improvements made to the method's implementation over time

        """

    def __init__(self, input_data: List[str], needed_entities: List[str], code: List[str], code_reference: List[str],
                 has_code: List[bool], output: List[str], output_meaning: List[str], metrics: List[str],
                 ideal_value: List[str],
                 metric_meaning: List[str], threshold: List[str], visualization: List[str], updates: List[str]):
        self.input_data = self.clear_multiple_string(input_data)
        self.needed_entities = self.clear_multiple_string(needed_entities)
        self.code = self.clear_multiple_string(code)
        self.code_reference = self.clear_multiple_string(code_reference)
        self.has_code = self.clear_multiple_string(has_code)
        self.output = self.clear_multiple_string(output)
        self.output_meaning = self.clear_multiple_string(output_meaning)

        # Create metrics
        metric_names = self.clear_multiple_string(metrics)
        metric_ideal_values = self.map_primary_to_secondary(metrics, ideal_value)
        metric_meaning = self.map_primary_to_secondary(metrics, metric_meaning)
        metric_threshold = self.map_primary_to_secondary(metrics, threshold)
        metric_visualization = self.map_primary_to_secondary(metrics, visualization)
        self.metrics: List[Metric] = []
        for name in metric_names:
            self.metrics.append(Metric(name=name, meaning=self.clear_single_string(metric_meaning[name]),
                                       ideal_value=self.clear_single_string(metric_ideal_values[name]),
                                       threshold=self.clear_single_string(metric_threshold[name]),
                                       visualization=self.clear_multiple_string(metric_visualization[name])))

        self.updates = self.clear_multiple_string(updates)

    def __repr__(self):
        return repr(self.__dict__)

    def create_dependencies(self):
        """
        From the relations/dependencies of the implementation rows create the "sub-objects", for example the inputs/outputs/metrics.
        :return:
        """
        pass


class SimpleMethod:
    def __init__(self, overview: MethodOverview, lifecycle: MethodLifecycle, implementation: MethodImplementation):
        self.overview = overview
        self.lifecycle = lifecycle
        self.implementation = implementation

    def create_json_format(self) -> dict:
        """
        This function aims to create json -like representation of a SimpleMethod instance to be inserted in a KG.
        It uses a dictionary, where also all the attributes and relationships are contained.
        :return:
        """
        """ Method """
        # Meta-data
        code_name = self.overview.method + ' Code'
        metric_names = []
        for m in self.implementation.metrics:
            metric_names.append(m.name)
        name = self.overview.method
        attributes = {
            'description': self.overview.description,
            'additional_info': self.overview.additional_info,
            'lifecycle_info': self.lifecycle.lifecycle_info
        }

        relationships = {
            'HAS_LIMITATION': {
                'LIMITATION': self.overview.limitations
            },
            'HAS_LIMITATION_KEYWORD': {
                'LIMITATION_KEYWORD': self.overview.limitation_keywords
            },
            'HAS_CONFLICTS': {
                'CONFLICT': self.overview.conflicts
            },
            'HAS_CONFLICT_KEYWORD': {
                'CONFLICT_KEYWORD': self.overview.conflict_keywords
            },
            'HAS_REFERENCE': {
                'REFERENCE': self.overview.references
            },
            'HAS_METRIC': {
                'METRIC': metric_names
            },
            'HAS_CODE': {
                'CODE': [code_name]
            },
            'HAS_STAGE': {
                'STAGE': self.lifecycle.stage
            },
            'HAS_DETAILED_STAGE': {
                'DETAILED_STAGE': self.lifecycle.detailed_stage
            },
            'HAS_CHARACTERISTIC': {
                "CHARACTERISTIC": self.lifecycle.characteristics
            },
            'HAS_ACTOR': {
                'AI_ACTOR': self.lifecycle.ai_actors
            },
            'HAS_ENTITY': {
                'ENTITY': self.lifecycle.entities
            },
            'HAS_INPUT': {
                'INPUT': self.implementation.input_data
            },
            'HAS_NEEDED_ENTITIES': {
                'INPUT_ENTITIES': self.implementation.needed_entities
            },
            'HAS_OUTPUT': {
                'OUTPUT': self.implementation.output
            },
            'HAS_UPDATE': {
                'UPDATE': self.implementation.updates
            },
            'HAS_PERSPECTIVE': {
                "PERSPECTIVE": self.overview.perspective
            }
        }
        nodes_dict = {'METHOD': [{
            'name': name,
            'attributes': attributes,
            'relationships': relationships
        }]}
        return create_kg_dicts(nodes_dict=nodes_dict, relationships=relationships, metrics=self.implementation.metrics,
                               code_reference=self.implementation.code_reference, code=self.implementation.code,
                               output_meaning=self.implementation.output_meaning)

    def create_graph(self):
        """
        Processes a dictionary of nodes, merges nodes into the database,
        and establishes relationships as specified.
        """
        node_dict = self.create_json_format()

        for node_type, nodes in node_dict.items():
            for node in nodes:
                merge_node(node_type, node)
                create_relationships(node_type, node)
