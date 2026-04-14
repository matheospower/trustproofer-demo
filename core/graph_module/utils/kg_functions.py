from core.config.connections_config import kg
from typing import Dict, List


def delete_relationships_with_node_id(node_id: int):
    cypher_query = """
        MATCH (node)
        WHERE id(node) = $node_id
        OPTIONAL MATCH (node)-[r]-()
        DELETE r
        RETURN id(node) AS node_id
        """
    return kg.query(cypher_query, params={'node_id': node_id})


def delete_all_sut_nodes():
    cypher_query = """MATCH (n:SYSTEM) DETACH DELETE n"""
    kg.query(cypher_query)


def merge_node(node_type, node):
    """
    Merges a single node into the database based on provided node type and attributes.

    Parameters:
    - node_type (str): The type of the node to merge.
    - node (dict): A dictionary containing the node's name and attributes.
    """
    # Determine node name for query
    node_name = node['name'][0] if isinstance(node['name'], list) and node['name'] else node['name']

    cypher_query = f"""
    MERGE (node:{node_type} {{name: $name}})
    SET node += $attributes
    RETURN id(node) AS node_id
    """
    return kg.query(cypher_query, params={'name': node_name, 'attributes': node['attributes']})


def create_relationships(node_type, node):
    """
    Creates relationships for a node based on the specified relationship structure in the node dictionary.

    Parameters:
    - node_type (str): The type of the node for which relationships are to be created.
    - node (dict): A dictionary containing the node's relationships.
    """
    if not node['relationships']:
        return

    for relationship_type, targets in node['relationships'].items():
        for target_node_type, target_names in targets.items():
            ensure_and_link_nodes(node_type, node['name'], relationship_type, target_node_type, target_names)


def ensure_and_link_nodes(node_type, node_name, relationship_type, target_node_type, target_names):
    """
    Ensures target nodes exist and creates a specified relationship from the source node to each target node.

    Parameters:
    - node_type (str): The type of the source node.
    - node_name (str): The name of the source node.
    - relationship_type (str): The type of relationship to create.
    - target_node_type (str): The type of the target nodes.
    - target_names (list of str): Names of the target nodes.
    """

    for target_name in target_names:
        target_name = target_name[0] if isinstance(target_name, list) else target_name
        cypher_query = f"""
        MERGE (target:{target_node_type} {{name: $target_name}})
        WITH target
        MATCH (source:{node_type} {{name: $node_name}})
        MERGE (source)-[r:{relationship_type}]->(target)
        """
        kg.query(cypher_query, params={'target_name': target_name, 'node_name': node_name})


def create_kg_dicts(nodes_dict: Dict, relationships: Dict, metrics=None, code_reference=None, code=None,
                    output_meaning: List = None):
    for key, value in relationships.items():
        for k, v in value.items():
            if v is None:
                break
            if k == 'METRIC':
                temp_list = []
                for m in metrics:
                    temp_dict = {
                        'name': m.name,
                        'attributes': {'meaning': m.meaning,
                                       'ideal_value': m.ideal_value,
                                       'threshold': m.threshold}}
                    if m.visualization is None:
                        temp_dict['relationships'] = {}
                    else:
                        temp_dict['relationships'] = {
                            'HAS_VISUALIZATION': {
                                'VISUALIZATION': m.visualization
                            }}

                    temp_list.append(temp_dict)
                nodes_dict[k] = temp_list
            elif k == 'CODE':
                nodes_dict[k] = [
                    {
                        'name': v,
                        'attributes': {
                            'references': code_reference,
                            'urls': code,
                            'code': ''
                        },
                        'relationships': {}
                    }
                ]
            elif k == 'OUTPUT':
                if v is not None:
                    temp_list = []
                    for out in v:
                        if output_meaning:
                            temp_output_meaning = output_meaning[v.index(out)]
                        else:
                            temp_output_meaning = []
                        temp_dict = {
                            'name': out,
                            'attributes': {
                                'output_meaning': temp_output_meaning
                            },
                            'relationships': {}
                        }
                        temp_list.append(temp_dict)
                    nodes_dict[k] = temp_list
            elif isinstance(v, str):
                nodes_dict[k] = [{
                    'name': v,
                    'attributes': {},
                    'relationships': {}
                }]
                pass
            elif isinstance(v, list):
                temp_list = []
                for item in v:
                    temp_list.append({
                        'name': item,
                        'attributes': {},
                        'relationships': {}
                    })
                nodes_dict[k] = temp_list
            else:
                raise ValueError('Something went wrong :(')

    return nodes_dict
