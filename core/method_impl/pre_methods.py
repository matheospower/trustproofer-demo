from aif360.algorithms.preprocessing.optim_preproc import OptimPreproc
from aif360.algorithms.preprocessing.reweighing import Reweighing
from aif360.algorithms.preprocessing import DisparateImpactRemover
from aif360.algorithms.preprocessing.lfr import LFR
from aif360.datasets import BinaryLabelDataset, StandardDataset
from typing import Union, List
from abc import ABC, abstractmethod


class PreProcessAlgo(ABC):
    @abstractmethod
    def c_fit(self, *args, **kwargs) -> ('PreProcessAlgo', dict):
        pass

    @abstractmethod
    def c_prepare(self, train_dataset: Union[StandardDataset, BinaryLabelDataset],
                  valid_dataset: Union[StandardDataset, BinaryLabelDataset],
                  test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) \
            -> (Union[StandardDataset, BinaryLabelDataset],
                Union[StandardDataset, BinaryLabelDataset],
                Union[StandardDataset, BinaryLabelDataset]):
        pass


class CustomOptimPreproc(OptimPreproc, PreProcessAlgo):
    def __init__(self, optimizer, optim_options, unprivileged_groups=None,
                 privileged_groups=None, verbose=False, seed=None, **kwargs):
        super().__init__(optimizer, optim_options, unprivileged_groups,
                         privileged_groups, verbose, seed, **kwargs)

    def c_fit(self, dataset, **kwargs) -> ('PreProcessAlgo', dict):
        self.fit(dataset)
        return self, {}

    def c_prepare(self, train_dataset: Union[StandardDataset, BinaryLabelDataset],
                  valid_dataset: Union[StandardDataset, BinaryLabelDataset],
                  test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset], dict):
        train_dataset_transformed = self.transform(train_dataset)
        train_dataset_transformed = train_dataset.align_datasets(train_dataset_transformed)

        valid_dataset_transformed = self.transform(valid_dataset)
        valid_dataset_transformed = valid_dataset.align_datasets(valid_dataset_transformed)

        test_dataset_transformed = self.transform(test_dataset)
        test_dataset_transformed = test_dataset.align_datasets(test_dataset_transformed)

        return train_dataset_transformed, valid_dataset_transformed, test_dataset_transformed, {}


class CustomReweighing(Reweighing, PreProcessAlgo):
    def __init__(self, unprivileged_groups, privileged_groups, **kwargs):
        super().__init__(unprivileged_groups, privileged_groups, **kwargs)

    def c_fit(self, dataset, **kwargs) -> ('PreProcessAlgo', dict):
        self.fit(dataset)
        return self, {}

    def c_prepare(self, train_dataset: Union[StandardDataset, BinaryLabelDataset],
                  valid_dataset: Union[StandardDataset, BinaryLabelDataset],
                  test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset], dict):
        train_dataset_transformed = self.transform(train_dataset)

        valid_dataset_transformed = self.transform(valid_dataset)

        test_dataset_transformed = self.transform(test_dataset)

        return_dict = {'sample_weight': train_dataset_transformed.instance_weights}
        return train_dataset_transformed, valid_dataset_transformed, test_dataset_transformed, return_dict


class CustomDisparateImpactRemover(DisparateImpactRemover, PreProcessAlgo):
    def __init__(self, sensitive_attribute: str, repair_level=1.0, **kwargs):
        super().__init__(repair_level=repair_level, sensitive_attribute=sensitive_attribute, **kwargs)

    def c_fit(self, dataset, **kwargs) -> ('PreProcessAlgo', dict):
        self.fit(dataset)
        return self, {}

    def c_prepare(self, train_dataset: Union[StandardDataset, BinaryLabelDataset],
                  valid_dataset: Union[StandardDataset, BinaryLabelDataset],
                  test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset], dict):
        train_dataset_transformed = self.fit_transform(train_dataset)

        valid_dataset_transformed = self.fit_transform(valid_dataset)

        test_dataset_transformed = self.fit_transform(test_dataset)

        return_dict = {}
        return train_dataset_transformed, valid_dataset_transformed, test_dataset_transformed, return_dict


class CustomLFR(LFR, PreProcessAlgo):
    def __init__(self, unprivileged_groups,
                 privileged_groups,
                 k=5,
                 Ax=0.01,
                 Ay=1.0,
                 Az=50.0,
                 print_interval=250,
                 verbose=0,
                 seed=None, **kwargs):
        super().__init__(unprivileged_groups,
                         privileged_groups,
                         k=k,
                         Ax=Ax,
                         Ay=Ay,
                         Az=Az,
                         print_interval=print_interval,
                         verbose=verbose,
                         seed=seed, **kwargs)

    def c_fit(self, dataset, maxiter=500, maxfun=500, **kwargs) -> ('PreProcessAlgo', dict):
        self.fit(dataset, maxiter=500, maxfun=500)
        return self, {}

    def c_prepare(self, train_dataset: Union[StandardDataset, BinaryLabelDataset],
                  valid_dataset: Union[StandardDataset, BinaryLabelDataset],
                  test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset], dict):
        train_dataset_transformed = self.transform(train_dataset)

        valid_dataset_transformed = self.transform(valid_dataset)

        test_dataset_transformed = self.transform(test_dataset)

        return_dict = {}
        return train_dataset_transformed, valid_dataset_transformed, test_dataset_transformed, return_dict