import pandas as pd
from enum import Enum
from typing import Type

def load_enums(file_path: str):
    if 'xlsx' in file_path:
        df = pd.read_excel(file_path).drop([0, 1]).reset_index(drop=True)
    else:
        raise NotImplementedError('So far only loading form xlsx is implemented.')
    return df


# Function to create enums from a dataframe
def create_enums_from_dataframe(df: pd.DataFrame, column: str) -> Type[Enum]:
    unique_values = df[column].unique()
    unique_values = pd.Series(unique_values).dropna().tolist()
    enum_name = f"{column.capitalize()}Enum"
    enum_dict = {value.strip().replace(" ", "_").upper(): value.strip() for value in unique_values}

    return Enum(enum_name, enum_dict)
