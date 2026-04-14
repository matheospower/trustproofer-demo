from typing import List, Dict, Any, get_args, get_origin
from pydantic import BaseModel, ValidationError
from core.graph_module.utils.kg_functions import *
from core.env_module.utils.format_helpers import *
import inspect
import os

method_description_file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'data',
                                                            'cards', 'MethodDescriptions.xlsx'))
my_df = load_enums(method_description_file_path)

Stage = create_enums_from_dataframe(my_df, "Stage")
Entity = create_enums_from_dataframe(my_df, "Entity Dimension")
Characteristic = create_enums_from_dataframe(my_df, "Characteristics")
DetailedStage = create_enums_from_dataframe(my_df, "Sub-process")


class SUT(BaseModel):
    stage: Stage
    entities: List[Entity]
    characteristics: List[Characteristic]
    detailed_stage: List[DetailedStage] = ['Undefined']
    name: str = "TestingSUT"
    description: str = "This is a very good SUT!"
    my_id: int = None

    def get_attribute_dict(self, attribute_name: str) -> Dict[str, Any]:
        if hasattr(self, attribute_name):
            return {attribute_name: getattr(self, attribute_name)}
        else:
            raise KeyError(f"{attribute_name} is not a valid attribute of {self.__class__.__name__}")

    def save_to_kg(self):
        relationships = {
            'HAS_STAGE': {
                'STAGE': [self.stage.value]
            },
            # 'HAS_DETAILED_STAGE': {
            #     'DETAILED_STAGE': [v.value for v in self.detailed_stage]
            # },
            'HAS_CHARACTERISTIC': {
                "CHARACTERISTIC": [v.value for v in self.characteristics]
            },
            'HAS_ENTITY': {
                'ENTITY': [v.value for v in self.entities]
            }
        }
        nodes_dict = {'SYSTEM': [{
            'name': self.name,
            'attributes': self.get_attribute_dict(attribute_name="description"),
            'relationships': relationships
        }]}
        create_kg_dicts(nodes_dict=nodes_dict, relationships=relationships)

        for node_type, nodes in nodes_dict.items():
            for node in nodes:
                response_list = merge_node(node_type, node)
                if node_type == 'SYSTEM':
                    self.my_id = response_list[0]['node_id']
                create_relationships(node_type, node)
        return relationships

    def update(self, update_dict: Dict[str, Any]):
        """
        Update instance attributes based on a provided dictionary.

        Args:
            update_dict (Dict[str, Any]): A dictionary containing the attributes and their new values.

        Raises:
            KeyError: If an attribute does not exist.
            ValueError: If validation fails after updating the attributes.

        Example:
            # >>> sut_instance.update({"name": "UpdatedSUT", "stage": "Stage 2"})
        """
        if not self.my_id:
            raise ImportError("The SUT entity has not id. Initialize the instance first and then try to make changes.")
        for key, value in update_dict.items():
            if key == "my_id":
                break
            if hasattr(self, key):
                field_type = self.__annotations__.get(key, None)
                if field_type and inspect.isclass(field_type) and issubclass(field_type, Enum):
                    # Convert string to Enum if necessary
                    if isinstance(value, str):
                        value = field_type(value)
                elif get_origin(field_type) is list and get_args(field_type):
                    list_type = get_args(field_type)[0]
                    if inspect.isclass(list_type) and issubclass(list_type, Enum):
                        # Convert list of strings to list of Enums if necessary
                        if isinstance(value, list):
                            value = [list_type(v) if isinstance(v, str) else v for v in value]

                setattr(self, key, value)
            else:
                raise KeyError(f"{key} is not a valid attribute of {self.__class__.__name__}")
        delete_relationships_with_node_id(node_id=self.my_id)
        self.save_to_kg()

        # Re-validate the instance after updates
        try:
            self.__class__.validate(self)
        except ValidationError as e:
            raise ValueError(e.errors())

    def append_to_list(self, attribute_name: str, items: List[Any]):
        """
        Append items to list attributes.

        Args:
            attribute_name (str): The name of the list attribute to append to.
            items (List[Any]): A list of items to append to the attribute.

        Raises:
            KeyError: If the attribute does not exist.
            TypeError: If the attribute is not a list.
            ValueError: If validation fails after appending the items.

        Example:
            # >>> sut_instance.append_to_list("entities", [Entity(name="Entity2")])
        """
        if not self.my_id:
            raise ImportError("The SUT entity has not id. Initialize the instance first and then try to make changes.")
        if hasattr(self, attribute_name) and attribute_name != "my_id":
            attribute = getattr(self, attribute_name)
            if isinstance(attribute, list):
                field_type = self.__annotations__.get(attribute_name, None)
                if get_origin(field_type) is list and get_args(field_type):
                    list_type = get_args(field_type)[0]
                    if inspect.isclass(list_type) and issubclass(list_type, Enum):
                        # Convert list of strings to list of Enums if necessary
                        items = [list_type(v) if isinstance(v, str) else v for v in items]

                attribute.extend(items)
                # Re-validate the instance after updates
                try:
                    self.__class__.validate(self)
                except ValidationError as e:
                    raise ValueError(e.errors())
            else:
                raise TypeError(f"{attribute_name} is not a list attribute")
        else:
            raise KeyError(f"{attribute_name} is not a valid attribute of {self.__class__.__name__}")
        delete_relationships_with_node_id(node_id=self.my_id)
        self.save_to_kg()

    def find_related_nodes(self):
        cypher_query = """
        MATCH (node)-[r]-(related)
        WHERE id(node) = $node_id
        RETURN related, labels(related) as type
        """
        result = kg.query(cypher_query, params={'node_id': self.my_id})
        # print(result)
        # related_nodes = [record["related"] for record in result]
        # return related_nodes
        # Initialize a dictionary to store the related nodes by their types
        related_nodes_by_type = {}

        # Process the results
        for record in result:
            related_node = record["related"]
            node_labels = record["type"]

            # Assume the first label is the type
            if node_labels:
                node_type = node_labels[0]
                if node_type not in related_nodes_by_type:
                    related_nodes_by_type[node_type] = []
                related_nodes_by_type[node_type].append(related_node)

        return related_nodes_by_type

    def find_method_nodes(self, related_nodes_by_type, filter_labels=None):
        # Use filter_labels if provided, otherwise use all labels from related_nodes_by_type
        labels = filter_labels if filter_labels else list(related_nodes_by_type.keys())

        # Build the dynamic Cypher query
        match_conditions = [f"MATCH (method:METHOD)-[]->(:{label})" for label in labels]

        # Combine the match conditions
        match_condition_str = "\n".join(match_conditions)

        cypher_query = f"""
                {match_condition_str}
                RETURN method, ID(method) as id
                """

        result = kg.query(cypher_query)

        # Extract and return the METHOD nodes
        method_nodes = [(record["method"]['name'], record["id"]) for record in result]
        return method_nodes

    @staticmethod
    def delete_other_sut():
        delete_all_sut_nodes()


mple = SUT(stage="Develop", entities=['Data'], characteristics=['Model centric'],
           detailed_stage=['Model Evaluation'])

# recently commented out
# print(mple)

# print(type(mple.entities[0]))
# print(mple.json())
# mple.save_to_kg()
#
# update_values = {
#     'entities': ['Model'],
#     'characteristics': ['post-processing'],
#     'detailed_stage': ["Model Deployment"],
#     "my_id": 123,
# }
# mple.update(update_values)
# print(mple.json())

# update_values = {
#     'entities': ['Model'],
#     # 'characteristics': ['post-processing'],
#     'detailed_stage': ["Model Deployment", "Model Evaluation"],
#     # "my_id": 123,
# }
# mple.update(update_values)
# print(mple.json())
# print(mple)
#
# new_detailed_stage = ["Model Tuning", "Model Design"]
# mple.append_to_list('detailed_stage', new_detailed_stage)
# print(mple)
#
# update_values = {
#     # 'entities': ['Model'],
#     # 'characteristics': ['post-processing'],
#     'detailed_stage': ["Model Deployment"],
#     # "my_id": 123,
# }
# mple.update(update_values)
# print(mple)
# print(mple.my_id)
# mple.save_to_kg()
# print(mple.my_id)
#
# print("@@@@@@@@@")
# print(mple.find_related_nodes())
#
# print("@@@@@@@@@")
# print(mple.find_method_nodes(mple.find_related_nodes(), filter_labels=['ENTITY', 'STAGE']))
