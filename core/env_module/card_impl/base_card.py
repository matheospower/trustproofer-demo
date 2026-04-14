from pydantic import BaseModel
from pydantic import BaseModel
import json
import os


class BaseCard(BaseModel):
    """A base class representing a card.

    Attributes:
        card_name (str): The name of the card, default is "Sample Card Name".
        filepath (str): The path to the directory where card files are stored.
    """
    card_name: str = "Sample Card Name"
    filepath: str = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Cards')

    class Config:
        validate_assignment = True

    def update(self, **new_data):
        """Update the card attributes with new data.

        Args:
            **new_data (dict): A dictionary containing the new attribute values.
        """
        for field, value in new_data.items():
            setattr(self, field, value)

    def save_to_json(self):
        """Save the card data to a JSON file."""
        filename = f"{self.card_name}.json".replace(' ', '_').lower()
        full_path = os.path.join(self.filepath, filename)
        os.makedirs(self.filepath, exist_ok=True)  # Create directory if it does not exist
        with open(full_path, 'w') as f:
            json.dump(self.dict(), f)

    def load_from_json(self, card_name=None):
        """Load card data from a JSON file and return a BaseCard instance.

        This method attempts to load card data from a JSON file based on the provided `card_name`. If no name is
        provided, it will attempt to use the current object's `card_name` attribute. The data in the JSON file should
        be formatted as a dictionary with keys matching the attributes of this class.

        Args: card_name (str, optional): The name of the card to load from the JSON file. If not provided,
        it will use the object's `card_name` attribute. Defaults to None.

        Returns:
            BaseCard: An instance of this class with its attributes filled in from the JSON data.

        Raises:
            ValueError: If no card name is provided and the current object does not have a `card_name` attribute set.
            FileNotFoundError: If the JSON file for the specified or current `card_name` does not exist.
        """
        if card_name is None and hasattr(self, "card_name"):
            card_name = self.card_name
        elif card_name is None:
            raise ValueError("No card name provided.")

        filename = f"{card_name.replace(' ', '_').lower()}.json"
        full_path = os.path.join(self.filepath, filename)

        if not os.path.isfile(full_path):
            raise FileNotFoundError(f"No card data found for '{card_name}'.")

        with open(full_path, 'r') as f:
            data = json.load(f)
        return self.update(**data)
