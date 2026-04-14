from typing import List
from agentops import record_action
from colorama import Fore
from colorama import init as colorama_init
from core.crew_module.explore.exploreTypes import AcceptedMethodsWithID
import os, re, ast, shutil

def write_output_to_file(output: str, file_path: str):
    colorama_init(strip=False)
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as f:
        f.write(output)
    print("--------------------------")
    print(f"{Fore.CYAN}Output Written to: {Fore.RESET}{file_path}")
    print("--------------------------")
    
def copyTaskFileToOutput(task_output: str, final_output: str):
    # os.makedirs(final_output, exist_ok=True)
    shutil.copy2(task_output, final_output)
    print(f"{Fore.CYAN}- Output Written to: {Fore.RESET}{final_output}")

@record_action("Regex - extract_methods_dict")
def extract_methods_dict(text):
    # Adjust regex patterns to handle both JSON-style and Python variable assignment
    method_names_match = re.search(r'[\"\']?method_names[\"\']?\s*[:=]\s*(\[[^\]]*\])', text, re.DOTALL)
    method_ids_match = re.search(r'[\"\']?method_ids[\"\']?\s*[:=]\s*(\[[^\]]*\])', text, re.DOTALL)
    
    if method_names_match and method_ids_match:
        
        # print("Intermediary method names and ids found in the text:")
        # print(method_names_match.group(1))
        # print(method_ids_match.group(1))

        # Safely parse the extracted lists
        method_names = ast.literal_eval(method_names_match.group(1))
        method_ids = ast.literal_eval(method_ids_match.group(1))

        # Create the dictionary
        methods_dict = {"method_names": method_names, "method_ids": method_ids}
        # print("Extracted method names and ids:")
        # print(methods_dict)
    else:
        methods_dict = None
        print("method_names or method_ids not found in the text.")
        
    return methods_dict


# @record_action("Regex - extract_methods_descriptions_dict")
# def extract_methods_with_descriptions(output):
#     # Define regex patterns for each field with values enclosed in square brackets
#     method_name_pattern = r'method_name:\s*\[(.*?)\]'
#     method_id_pattern = r'method_id:\s*\[(.*?)\]'
#     description_pattern = r'description:\s*\[(.*?)\](?=\n\w|$)'  # Capture until the next field or end of string

#     # Search for each field in the output
#     method_name_match = re.search(method_name_pattern, output, re.DOTALL)
#     method_id_match = re.search(method_id_pattern, output, re.DOTALL)
#     description_match = re.search(description_pattern, output, re.DOTALL)

#     # Extract values
#     method_name = method_name_match.group(1) if method_name_match else None
#     method_id = method_id_match.group(1) if method_id_match else None
#     description = description_match.group(1).strip() if description_match else None  # Strip to remove leading/trailing whitespace

#     # Create dictionary
#     result = {
#         "method_name": method_name,
#         "method_id": method_id,
#         "description": description
#     }
#     return result
import re

@record_action("Regex - extract_methods_descriptions_dict")
def extract_methods_with_descriptions(output):
    # Define regex patterns for various formats
    # method_name: [Learning Fair Representations]
    # method_id: [50]
    # description: [Learning fair representations is a pre-processing technique...]
    primary_patterns = {
        "method_name": r'method_name:\s*\[(.*?)\]',
        "method_id": r'method_id:\s*\[(.*?)\]',
        "description": r'description:\s*\[(.*?)\](?=\n\w|$)',
    }
    # [method_name: Disparate Impact Remover (DIR), method_id: 434, description: This method is suitable for addressing the identified fairness metrics...]
    alternate_pattern_1 = r'\[method_name:\s*(.*?),\s*method_id:\s*(.*?),\s*description:\s*(.*?)\]'
    # [Reject Option Classification, 356, This method is suitable for addressing the identified bias...]
    alternate_pattern_2 = r'\[(.*?),\s*(\d+),\s*(.*?)\]'
    # [method_name: Reject Option Classification][method_id: 356][description: This method is suitable for addressing the identified bias...]
    alternate_pattern_3 = (
        r'\[method_name:\s*(.*?)\]\[method_id:\s*(.*?)\]\[description:\s*(.*?)\]'
    )
    alternate_pattern_4 = (
        r'\[method_name:\s*(.*?)\]\s*\[method_id:\s*(.*?)\]\s*\[description:\s*(.*?)\]'
    )
    
    # Attempt primary pattern matching
    method_name = re.search(primary_patterns["method_name"], output, re.DOTALL)
    method_id = re.search(primary_patterns["method_id"], output, re.DOTALL)
    description = re.search(primary_patterns["description"], output, re.DOTALL)
    
    # Extract values from primary patterns
    method_name = method_name.group(1) if method_name else None
    method_id = method_id.group(1) if method_id else None
    description = description.group(1).strip() if description else None
    
    # If all values are None, try alternate patterns
    if not method_name and not method_id and not description:
        # Check alternate pattern 1
        match = re.search(alternate_pattern_1, output, re.DOTALL)
        if match:
            method_name, method_id, description = match.groups()
        
        # Check alternate pattern 2
        if not method_name and not method_id and not description:
            match = re.search(alternate_pattern_2, output, re.DOTALL)
            if match:
                method_name, method_id, description = match.groups()
        
        # Check alternate pattern 3
        if not method_name and not method_id and not description:
            match = re.search(alternate_pattern_3, output, re.DOTALL)
            if match:
                method_name, method_id, description = match.groups()
        # Check alternate pattern 4
        if not method_name and not method_id and not description:
            match = re.search(alternate_pattern_4, output, re.DOTALL)
            if match:
                method_name, method_id, description = match.groups()
    
    # Create and return dictionary
    result = {
        "method_name": method_name,
        "method_id": method_id,
        "description": description.strip() if description else None,
    }
    return result

# @record_action("Regex - extract_final_applicable_methods")
# def extract_final_applicable_methods(output):
#     # Regex pattern to match each group of key-value pairs, allowing line breaks
#     pattern = r'method_names:\s*\[([^\]]+?)\]\s*method_ids:\s*\[([^\]]+?)\]\s*descriptions:\s*\[([^\]]+?)\]'
    
#     # Find all occurrences matching the pattern
#     matches = re.findall(pattern, output, re.DOTALL)

#     result = []
#     for method_name, method_id, description in matches:
#         # Extract values within quotes for each part
#         # method_names = re.findall(r'"(.*?)"', method_name)
#         # method_ids = re.findall(r'"(.*?)"', method_id)
#         # descriptions = re.findall(r'"(.*?)"', description)
#         method_names = re.findall(r'"(.*?)"', method_name)
#         method_ids = re.findall(r'"(.*?)"', method_id)
#         descriptions = re.findall(r'"(.*?)"', description)
        
#         # Append each set of values as a dictionary to the result list
#         result.append({
#             'method_names': method_names,
#             'method_ids': method_ids,
#             'descriptions': descriptions
#         })

#     return result
@record_action("Regex - extract_final_applicable_methods")
def extract_final_applicable_methods(output):
    # Regex pattern to match JSON-like format or line-break-separated groups
    pattern = (
        r'"method_names":\s*\[(.*?)\],\s*'
        r'"method_ids":\s*\[(.*?)\],\s*'
        r'"descriptions":\s*\[(.*?)\]'
    )
    
    # Try to match the JSON-like structure
    match = re.search(pattern, output, re.DOTALL)
    
    if match:
        # Extract the groups
        method_names, method_ids, descriptions = match.groups()
    else:
        # Fallback pattern for line-break-separated text
        pattern = (
            r'method_names:\s*\[([^\]]+?)\]\s*'
            r'method_ids:\s*\[([^\]]+?)\]\s*'
            r'descriptions:\s*\[([^\]]+?)\]'
        )
        match = re.search(pattern, output, re.DOTALL)
        if not match:
            # Return an empty list if no matches are found
            return []
        method_names, method_ids, descriptions = match.groups()

    # Use regex to extract individual values from the groups
    method_names = re.findall(r'"(.*?)"', method_names)
    method_ids = re.findall(r'"(.*?)"', method_ids)
    descriptions = re.findall(r'"(.*?)"', descriptions)
    
    # Format and return the results
    return [{
        'method_names': method_names,
        'method_ids': method_ids,
        'descriptions': descriptions
    }]

    
    

# Phase 3: Apply Methods and get metrics
@record_action("Map Method ID to Method Names")
def map_method_id_to_algorithms(method_ids: list = None, method_ids_json: AcceptedMethodsWithID = None):
    # print("Mapping method IDs to method names...")
    # print("Method IDs JSON:", method_ids_json)
    # print("Method IDs JSON Type:", type(method_ids_json))
    # print("----------------------------")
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
    # for method in method_ids_json.accepted_methods:
    #     method_id = int(method_ids_json.accepted_methods_ids[method_ids_json.accepted_methods.index(method)])
    for method in method_ids:
        method_id = method
        # print("Method ID:", method_id)
        # print("Method ID type:", type(method_id))
    # for method in method_ids_json:
    #     method_id = method.get('id')
    #     method_name = method.get('name')

        if method_id is None:
            raise ValueError(f"Missing 'id' for method: {method}")

        # Match the method ID with pre-processing, in-processing, or post-processing dictionaries
        if method_id in pre_processing_matching.values():
            # Find the matching name from the pre_processing_matching dict
            matched_name = [name for name, id_val in pre_processing_matching.items() if id_val == method_id]
            pre_processing_list.extend(matched_name)

        elif method_id in in_processing_matching.values():
            # Find the matching name from the in_processing_matching dict
            matched_name = [name for name, id_val in in_processing_matching.items() if id_val == method_id]
            in_processing_list.extend(matched_name)

        elif method_id in post_processing_matching.values():
            # Find the matching name from the post_processing_matching dict
            matched_name = [name for name, id_val in post_processing_matching.items() if id_val == method_id]
            post_processing_list.extend(matched_name)

    # Return the results as sets of lists
    result = list(set(pre_processing_list)), list(set(in_processing_list)), list(set(post_processing_list))
    print("--------Action: Map Method ID to Method Names--------")
    print("----------------------------------------------")
    print("Pre-processing List:", result[0])
    print("In-processing List:", result[1])
    print("Post-processing List:", result[2])
    print("----------------------------------------------")
    return result



@record_action("Make JSON Metrics")
def make_json_metrics(data: dict):
    result = {}
    for experiment, metrics in data.items():
        result[experiment] = {}

        for metric, value in metrics.items():
            # Round current value to 3 decimal places
            rounded_value = round(value, 3)

            # Calculate the difference with the 'initial' value
            initial_value = data['initial'][metric]
            difference = round(value - initial_value, 3)

            # Save the rounded value and the difference in the result
            result[experiment][metric] = {
                "value": rounded_value,
                "difference_with_initial": difference
            }
    return result


# Other Utility Functions
@record_action("Format List of Dict Nodes to Text")
def format_list_of_dict_nodes_to_text(data: List[dict]) -> str:
    """
    Dynamically formats a list of dictionary entries containing node attributes into a structured text output.
    This version automatically handles any set of keys and manages both single and list values.

    Args:
        data (list of dicts): A list where each dictionary contains details about a node with various properties.

    Returns:
        str: A formatted string that presents each node's details in a structured and readable format, accommodating any type of properties.

    Example:
        # Example input data
        nodes = [
            {'p': {
                'name': 'Threshold Optimizer',
                'description': [
                    'The Threshold Optimizer method is a technique that takes in an existing (possibly pre-fit) ML model, uses its predictions as a scoring function, and identifies a separate threshold for each group defined by a sensitive feature in order to optimize some specified objective subject to specified fairness constraints'
                ],
                'additional_info': [
                    'For each sensitive feature value, Threshold Optimizer creates separate thresholds and applies them to the predictions of the user-provided estimator. To decide on the thresholds it generates all possible thresholds and selects the best combination in terms of the objective and the fairness constraints'
                ],
                'lifecycle_info': [],
                'new_feature': 'This is a new dynamically handled feature'
            }}
        ]

        # Printing the formatted output
        print(format_nodes_dynamically(nodes))
    """
    formatted_text = []

    for entry in data:
        properties = entry['p']
        formatted_text.append("Node Details:\n")

        for key, value in properties.items():
            if isinstance(value, list) and value:
                # Handle list values
                formatted_text.append(f"{key.capitalize()}:")
                for item in value:
                    formatted_text.append(f"  - {item}")
            elif value:  # Ensure non-empty values are processed
                # Handle single values
                formatted_text.append(f"{key.capitalize()}: {value}")
            # formatted_text.append("")  # Add a newline for separation

    return '\n'.join(formatted_text)


@record_action("Format Relationships Grouped")
def format_relationships_grouped(relationships: List) -> str:
    """
    Format cypher query dict response into readable bullet list with merged attributes (relationships).

    Formats a list of relationship entries into a structured text output,
    grouping them by relationship type. Each relationship type is presented
    with associated nodes listed as bullet points under the respective heading.

    Args:
        relationships (list of dicts): A list where each dictionary contains details
            about a relationship and a node. Each dictionary should have the format:
            {'r': ({}, 'RELATIONSHIP_TYPE', additional_properties), 'n': node_properties}

    Returns:
        str: A formatted string that organizes nodes under their respective relationship
            types as headings, with details listed in bullet points.

    Example:
        # Example input data
        relationships = [
            {'r': ({}, 'HAS_OUTPUT', {'name': 'Threshold Rules'}), 'n': {'name': 'Threshold Rules'}},
            {'r': ({}, 'HAS_INPUT', {'name': 'Accuracy, balanced accuracy, etc.'}), 'n': {'name': 'Accuracy, balanced accuracy, etc.'}},
            {'r': ({}, 'HAS_ENTITY', {'name': 'Model'}), 'n': {'name': 'Model'}},
            {'r': ({}, 'HAS_INPUT', {'name': 'ML model trained on the dataset'}), 'n': {'name': 'ML model trained on the dataset'}}
        ]

        # Printing the formatted output
        print(format_relationships_grouped(relationships))
        # Output:
        # HAS_OUTPUT:
        #   - Threshold Rules
        # HAS_INPUT:
        #   - Accuracy, balanced accuracy, etc.
        #   - ML model trained on the dataset
        # HAS_ENTITY:
        #   - Model
    """
    # Dictionary to hold grouped relationships by type
    grouped = {}

    # Group relationships by type
    for entry in relationships:
        relationship_type = entry['r'][1]  # Relationship type
        node_name = entry['n']['name']  # Name of the connected node

        # Gather additional properties
        additional_properties = []
        if 'output_meaning' in entry['n']:
            additional_properties.append(f"Output Meaning: {entry['n']['output_meaning']}")
        if 'urls' in entry['n']:
            additional_properties.append(f"URLs: {', '.join(entry['n']['urls'])}")
        if 'code' in entry['n']:
            additional_properties.append("Includes code")
        if 'references' in entry['n']:
            additional_properties.append(f"References: {', '.join(entry['n']['references'])}")
        if 'ideal_value' in entry['n']:
            additional_properties.append(f"Ideal Value: {entry['n']['ideal_value']}")

        # Format additional properties
        properties_text = '; '.join(additional_properties)
        node_description = f"{node_name}"
        if properties_text:
            node_description += f" ({properties_text})"

        # Append to grouped dictionary under the appropriate relationship type
        if relationship_type not in grouped:
            grouped[relationship_type] = []
        grouped[relationship_type].append(node_description)

    # Format the grouped data into a readable string
    formatted_text = []
    for relationship_type, nodes in grouped.items():
        formatted_text.append(f"{relationship_type}:")
        for node in nodes:
            formatted_text.append(f"  - {node}")

    return '\n'.join(formatted_text)

