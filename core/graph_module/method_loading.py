import pandas as pd
from custom_classes import *
import logging

method_lifecycle_dict = {
    'stage': 'Stage',
    'sub_process': 'Sub-process',
    'characteristics': 'Characteristics',
    'ai_actors': 'AI Actors',
    'entities': 'Entity Dimension',
    'additional_info': 'Additional Information.1'
}
method_overview_dict = {
    'method': 'Method name',
    'description': 'Description',
    'additional_info': 'Additional Information',
    'limitations': 'Limitations',
    'limitation_keywords': 'Limitation Keywords',
    'conflicts': 'Conflicts',
    'conflict_keywords': 'Conflicts Keyword',
    'references': 'References',
    'perspective': 'Perspective'
}
method_implementation_dict = {
    'input_data': 'Input Data/Information',
    'needed_entities': 'Needed Entities',
    'code': 'Code',
    'code_reference': 'Code Reference',
    'has_code': 'Has Code?',
    'output': 'Output',
    'output_meaning': 'Meaning_Output',
    'metrics': 'Metrics',
    'ideal_value': 'Ideal value',
    'threshold': 'Threshold',
    'metric_meaning': 'Meaning_Metric',
    'visualization': 'Visualization',
    'updates': 'Updates'
}


def load_methods_from_card(file_path: str) -> List:
    """
        Load methods from a card file (currently only xlsx is supported).

        Args:
            file_path (str): The path to the card file.

        Returns:
            List[SimpleMethod]: A list of SimpleMethod objects loaded from the card file.

        Example:
            >>> methods = load_methods_from_card('methods.xlsx')
            >>> print(len(methods))  # prints the number of methods loaded
    """
    if 'xlsx' in file_path:
        df = pd.read_excel(file_path)
    else:
        raise NotImplementedError('So far only loading form xlsx is implemented.')
    ready_df = preprocess_df(df=df)
    method_list = create_methods(ready_df)

    return method_list


def preprocess_df(df: pd.DataFrame) -> pd.DataFrame:
    """
        Preprocess a DataFrame loaded from a card file.

        Args:
            df (pd.DataFrame): The DataFrame to be preprocessed.

        Returns:
            pd.DataFrame: The preprocessed DataFrame, with column types set,
                           'Method' column filled forward, and grouped by 'Method'.

        Example:
            >>> df = pd.read_excel('methods.xlsx')
            >>> preprocessed_df = preprocess_df(df)
            >>> print(preprocessed_df.head())  # prints the first few rows of the preprocessed DataFrame
    """
    # Get column types
    my_types = df.iloc[0]
    # Remove types row
    df = df.iloc[1:]
    # Fill NaN in 'Method' to make it easier to group
    # df['Method'] = df['Method'].ffill()
    df.loc[:, 'Method'] = df['Method'].ffill()


    # Group by 'Method' and aggregate other columns into lists
    return df.groupby('Method').agg(lambda x: list(x))


def create_methods(df: pd.DataFrame) -> List[SimpleMethod]:
    """
       Create a list of SimpleMethod objects from a preprocessed DataFrame.

       Args:
           df (pd.DataFrame): The preprocessed DataFrame.

       Returns:
           List[SimpleMethod]: A list of SimpleMethod objects created from the DataFrame.

       Example:
           >>> df = pd.read_excel('methods.xlsx')
           >>> preprocessed_df = preprocess_df(df)
           >>> methods = create_methods(preprocessed_df)
           >>> print(len(methods))  # prints the number of methods created
   """
    my_methods = []
    for index, row in df.iterrows():
        temp_method_lifecycle = MethodLifecycle(
            **{key: row[value] for key, value in method_lifecycle_dict.items()})
        try:
            temp_method_overview = MethodOverview(**{key: row[value] for key, value in method_overview_dict.items()})
        except Exception as e:
            logging.log(1, "e")
        temp_method_implementation = MethodImplementation(
            **{key: row[value] for key, value in method_implementation_dict.items()})

        temp_simple_method = SimpleMethod(overview=temp_method_overview, lifecycle=temp_method_lifecycle,
                                          implementation=temp_method_implementation)
        my_methods.append(temp_simple_method)
    return my_methods
