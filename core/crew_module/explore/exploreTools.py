import json
from crewai_tools import BaseTool
from rapidfuzz import fuzz
from core.crew_module.explore.exploreUtils import format_list_of_dict_nodes_to_text, format_relationships_grouped
from agentops import ToolEvent, record
from core.config.connections_config import kg, ollama_emb


class SemanticSearch(BaseTool):
    name: str = "Semantic Method search from Knowledge Graph tool"
    description: str = ("This tool can be used to semantically search methods from the knowledge graph. Provide the "
                        "necessary description to do the search, and you will get the similar nodes")
    sut_id: int

    def _run(self, description: str) -> str:
        tool_event = ToolEvent(name='Semantic Method search from Knowledge Graph tool', params={
            'description' : description
        })
        emb_query = ollama_emb.embed_query(description)

        subgraph_query = f"""
        MATCH (a)-[]->(intermediate)<-[]-(method:METHOD)-[]->(code:CODE)
        WHERE id(a) = {self.sut_id} AND code.references = ['AIF360']
        RETURN collect(id(method)) AS method_ids
        """
        subgraph_result = kg.query(subgraph_query)
        method_ids = subgraph_result[0]['method_ids']

        vector_query = """
        CALL db.index.vector.queryNodes(
          'method_index', // index name
          30, // topK neighbors to return
          $data //input vector
        )
        YIELD node, score
        WHERE ID(node) IN $method_ids
        RETURN node.name, ID(node) as id
        """

        # Run the query with the filtered nodes
        # --> This part breaks if embedding sizes do not match
        response = kg.query(vector_query, {'data': emb_query, 'method_ids': method_ids})
        
        # print("\n\n----------------------\n\n")
        # print("Response: ", response)
        # print("\n-----\n")
        # print("Subgraph Query: ", subgraph_query)
        # print("\n-----\n")
        # print("Subgraph Result: ", subgraph_result)
        # print("\n-----\n")
        # print("response type : ", type(response))
        # print("\n-----\n")      
        # print("\n\n----------------------\n\n")
        # print("Running full method info for method id: ", response[0]['id'])
        # final_output = response[:4]
        # for enum, method_and_id in enumerate(final_output):
        #     print("Method ID: ", method_and_id['id'])
        #     info = get_full_info(method_and_id['id'])
        #     final_output[enum]['info'] = info
        # print("\n\n----------------------\n\n")
        
        final_output = response
        # final_output = response
        # print("\n\n----------------------\n\n")
        # print("Final Output: ", final_output)
        # print("this is thpe: ", type(final_output))
        # print("this is type[0]: ", type(final_output[0]))
        # print("\n\n----------------------\n\n")
        
        
        tool_event.returns = final_output
        record(tool_event)
        return final_output
    
def get_full_info(method_id):
    tool_event = ToolEvent(name='Get full info of specific Method', params={
            'methodid' : method_id
        })
    response = kg.query(
        f"""MATCH (p:METHOD)
                    WHERE id(p) = $data
                    RETURN p
                """, {'data': int(method_id)}
    )
    if len(response) < 1:
        return f"Could not find a method with id: {method_id}. Please try again."

    response[0]['p'].pop('embedding', None)

    method_info = format_list_of_dict_nodes_to_text(response)

    response = kg.query(
        f"""MATCH (p:METHOD)-[r]->(n)
            WHERE id(p) = $data
            RETURN r,n
        """, {'data': int(method_id)}
    )
    focus_elements = ['HAS_OUTPUT', 'HAS_NEEDED_ENTITIES', 'HAS_INPUT', 'HAS_ENTITY', 'HAS_METRIC', 'HAS_CONFLICTS',
                        'HAS_LIMITATION']
    filtered_data = []
    for item in response:
        # Ensure the 'r' key exists and the structure is correct before accessing it
        if 'r' in item and isinstance(item['r'], tuple) and len(item['r']) >= 2:
            relationship_type = item['r'][1]  # Extract the relationship type
            if relationship_type in focus_elements:
                filtered_data.append(item)
    relationships = format_relationships_grouped(filtered_data)

    final_response = "Method info:\n" + method_info + "\n Adjacent nodes info:\n" + relationships
    # print(final_response)

    tool_event.returns = final_response
    record(tool_event)
    return final_response
    
    
class MethodFullInfoDemo(BaseTool):
    name: str = "Get full info of specific Method"
    description: str = (
        "This tools can be used to retrieve all the information for a specific method. By providing the id"
        " as an argument, the tool returns the attributes of the method as well as it's relationships with "
        "other nodes.")

    def _run(self, methodid: str) -> str:
        tool_event = ToolEvent(name='Semantic Method search from Knowledge Graph tool', params={
            'method_id' : methodid
        })
        final_response = f"This method with id: {methodid}, has this info (is a demo keep as is): \n"
        # print(final_response)

        # tool_event.returns = final_response
        # record(tool_event)
        tool_event.returns = final_response
        record(tool_event)
        return final_response
    
class MethodFullInfo(BaseTool):
    name: str = "Get full info of specific Method"
    description: str = (
        "This tools can be used to retrieve all the information for a specific method. By providing the id"
        " as an argument, the tool returns the attributes of the method as well as it's relationships with "
        "other nodes.")

    def _run(self, methodid: str) -> str:
        tool_event = ToolEvent(name='Get full info of specific Method', params={
            'methodid' : methodid
        })
        response = kg.query(
            f"""MATCH (p:METHOD)
                     WHERE id(p) = $data
                      RETURN p
                    """, {'data': int(methodid)}
        )
        if len(response) < 1:
            return f"Could not find a method with id: {methodid}. Please try again."

        response[0]['p'].pop('embedding', None)

        method_info = format_list_of_dict_nodes_to_text(response)

        response = kg.query(
            f"""MATCH (p:METHOD)-[r]->(n)
             WHERE id(p) = $data
              RETURN r,n
            """, {'data': int(methodid)}
        )
        focus_elements = ['HAS_OUTPUT', 'HAS_NEEDED_ENTITIES', 'HAS_INPUT', 'HAS_ENTITY', 'HAS_METRIC', 'HAS_CONFLICTS',
                          'HAS_LIMITATION']
        filtered_data = []
        for item in response:
            # Ensure the 'r' key exists and the structure is correct before accessing it
            if 'r' in item and isinstance(item['r'], tuple) and len(item['r']) >= 2:
                relationship_type = item['r'][1]  # Extract the relationship type
                if relationship_type in focus_elements:
                    filtered_data.append(item)
        relationships = format_relationships_grouped(filtered_data)

        final_response = "Method info:\n" + method_info + "\n Adjacent nodes info:\n" + relationships
        # print(final_response)

        tool_event.returns = final_response
        record(tool_event)
        return final_response
    

class NodeExistenceTool(BaseTool):
    name: str = "Node Existence Tool"
    description: str = ("This tool checks if nodes with similar names and specific IDs exist in the provided "
                        "knowledge graph. It uses fuzzy matching to check name similarity.")

    def _run(self, node_json: str) -> str:

        tool_event = ToolEvent(name='Node Existence Tool', params={
            'node_json' : node_json
        })
        # First, validate the JSON format
        try:
            nodes_data = json.loads(node_json)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON format: {str(e)}")

        # Ensure the JSON has the required format
        if not isinstance(nodes_data, list):
            raise ValueError("The input should be a list of dictionaries with 'name' and 'id' keys.")

        # Validate each item in the JSON
        for node in nodes_data:
            if 'name' not in node or 'id' not in node:
                raise ValueError(f"Each node must have a 'name' and 'id'. Found: {node}")

        results = []
        for node in nodes_data:
            node_name = node['name']
            node_id = node['id']

            # Search in the knowledge graph using the ID and fuzzy match for name
            try:
                match_result = self._check_node_existence(node_name, node_id)
                results.append(match_result)
            except Exception as e:
                return str(e)  # Return error as string in case of issues

        final_results = json.dumps(results, indent=2)
        tool_event.returns = final_results
        record(tool_event)
        return final_results
    
    def _check_node_existence(self, node_name: str, node_id: int) -> dict:
            """
            Check if a node with a similar name and given ID exists in the Neo4j knowledge graph.
            Uses fuzzy matching for the name and checks ID for exact match.
            """
            # Query to get nodes with a specific ID and retrieve their name for similarity check
            query = f"""
            MATCH (n)
            WHERE ID(n) = {int(node_id)}
            RETURN n.name AS name, ID(n) AS id
            """
            result = kg.query(query)

            # No match found
            if result is None or len(result) == 0:
                return {
                    "id": node_id,
                    "name": node_name,
                    "status": "Not Found",
                    "message": f"No node found with ID {node_id}"
                }

            record = result[0]
            db_name = record['name']

            # Use fuzzy matching to check name similarity
            similarity_score = fuzz.ratio(node_name.lower(), db_name.lower())
            if similarity_score >= 80:  # You can adjust the threshold as necessary
                return {
                    "id": node_id,
                    "name": node_name,
                    "status": "Found",
                }
            else:
                return {
                    "id": node_id,
                    "name": node_name,
                    "status": "Name Mismatch",
                    "message": f"Node ID {node_id} found, but the name '{node_name}' does not match closely enough."
                }