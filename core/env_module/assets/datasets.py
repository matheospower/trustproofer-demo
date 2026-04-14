from aif360.datasets import StandardDataset
import pandas as pd
from typing import List
from aif360.datasets.german_dataset import GermanDataset
from aif360.datasets.compas_dataset import CompasDataset
import os


class AIF360Dataset():
    def __init__(self, name: str, file_path: str):
        self.name = name
        self.file_path = file_path
        self.dataset = None  # This will be set in a separate method or during initialization if needed

    def load_and_prepare_dataset(self,
                                 protected_attribute_names: List[str],
                                 target_column: str,
                                 categorical_features: List[str],
                                 file_path: str = None,
                                 favorable_classes: List = None,
                                 column_headers: List[str] = None,
                                 features_to_drop: List[str] = None,
                                 na_values: List = None) -> StandardDataset:
        """
        Loads a dataset from a csv file and prepares it for use with the AIF360 library. This function reads a CSV file
        into a pandas DataFrame, processes it to convert categorical features, identifies favorable classes in protected
        attributes and target column, and returns a StandardDataset object.

            Parameters:
            file_path (str): The path to the csv file containing the dataset.
            protected_attribute_names ( List[str]): A list of column names that contain sensitive information about
                    individuals in the dataset. These are used for fairness metrics and mitigation algorithms.
            target_column (str): The name of the column that contains the outcome variable to be predicted.
            categorical_features (List[str]): A list of column names that contain categorical features. These will be
                    one-hot encoded.
            favorable_classes (List, optional): A list of values in the target column that represent desirable outcomes.
                If not provided, the maximum value in the target column is used as a default. Defaults to None.
            column_headers (List[str], optional): A list of column names to use for the DataFrame. If not provided, the
                first row of the csv file will be used as headers.Defaults to None.
            features_to_drop (List[str], optional): A list of column names to drop from the dataset.
                This can be useful for removing irrelevant or redundant features. Defaults to None.
            na_values (List,optional): A list of values that should be treated as missing data in the DataFrame.
                These will be replaced with NaN during loading. Defaults to an empty list.

            Returns:
                aif360.datasets.StandardDataset: An object containing the preprocessed dataset and metadata,
                suitable for use with AIF360 library functions.

            Raises:
                ValueError: If there is a mismatch between the number of columns in the file and the provided column headers
                            If not all target_columns are present in the dataset.
            """
        if na_values is None:
            na_values = []
        if features_to_drop is None:
            features_to_drop = []
        if file_path is None:
            file_path = self.file_path
        if not column_headers:
            df = pd.read_csv(file_path, skipinitialspace=True)
            column_names = list(df.columns)
        else:
            # Load dataframe with headers
            df = pd.read_csv(file_path, header=None, names=column_headers, skipinitialspace=True)

            # Check if number of columns in file matches expected number
            if len(df.columns) != len(column_headers):
                raise ValueError("Number of columns in the dataset does not match the provided column headers.")
            column_names = column_headers
        if target_column not in column_names:
            raise ValueError("Not all target_columns are present in the dataset.")

        # Find favorable and privileged classes in the target column and protected attributes
        if not favorable_classes:
            favorable_classes = [df[target_column].unique().max()]
        privileged_classes = [[df[attr].mode()[0]] for attr in protected_attribute_names]

        aif360_dataset = StandardDataset(
            df=df,
            label_name=target_column,
            protected_attribute_names=protected_attribute_names,
            favorable_classes=favorable_classes,
            privileged_classes=privileged_classes,
            categorical_features=categorical_features,
            features_to_drop=features_to_drop,
            na_values=na_values
        )

        return aif360_dataset


class AdultDataset(AIF360Dataset):
    def __init__(self,
                 name: str = 'adult',
                 ):
        file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'data',
                                                 'datasets', 'adult', 'adult.data'))
        super().__init__(name=name, file_path=file_path)
        self.dataset = self.load_adult_df(self.file_path)

    def load_adult_df(self, file_path: str) -> StandardDataset:
        return self.load_and_prepare_dataset(file_path=file_path, protected_attribute_names=['race', 'sex'],

                                             target_column='income-per-year',
                                             categorical_features=['workclass', 'education',
                                                                   'marital-status', 'occupation', 'relationship',
                                                                   'native-country'],
                                             column_headers=['age', 'workclass', 'fnlwgt', 'education',
                                                             'education-num', 'marital-status', 'occupation',
                                                             'relationship',
                                                             'race', 'sex', 'capital-gain', 'capital-loss',
                                                             'hours-per-week',
                                                             'native-country', 'income-per-year'],
                                             features_to_drop=['fnlwgt'],
                                             na_values=['?'], favorable_classes=['>50K', '>50K.'])


class CreditDataset(AIF360Dataset):
    def __init__(self,
                 name: str = 'german',
                 ):
        file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'data',
                                                 'datasets', 'german', 'german.data'))
        super().__init__(name=name, file_path=file_path)
        self.dataset = GermanDataset()


class CriminalDataset(AIF360Dataset):
    def __init__(self,
                 name: str = 'compas',
                 ):
        file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'data',
                                                 'datasets', 'Retation', 'Retention.csv'))
        super().__init__(name=name, file_path=file_path)
        self.dataset = CompasDataset()
