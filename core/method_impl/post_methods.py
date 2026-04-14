from aif360.algorithms.postprocessing.calibrated_eq_odds_postprocessing import CalibratedEqOddsPostprocessing
from aif360.algorithms.postprocessing import RejectOptionClassification
from aif360.algorithms.postprocessing import DeterministicReranking
from aif360.datasets import BinaryLabelDataset, StandardDataset
from typing import Union
from abc import ABC, abstractmethod


class PostProcessAlgo(ABC):
    @abstractmethod
    def c_fit(self, dataset_true, dataset_pred, **kwargs) -> ('PostProcessAlgo', dict):
        pass

    @abstractmethod
    def c_predict(self, test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) \
            -> (Union[StandardDataset, BinaryLabelDataset], dict):
        pass


class CustomCalibratedEqOddsPostprocessing(CalibratedEqOddsPostprocessing, PostProcessAlgo):
    def __init__(self, unprivileged_groups, privileged_groups,
                 cost_constraint='weighted', seed=None):
        super().__init__(unprivileged_groups=unprivileged_groups,
                         privileged_groups=privileged_groups,
                         cost_constraint=cost_constraint, seed=seed)

    def c_fit(self, dataset_true, dataset_pred, **kwargs) -> ('PostProcessAlgo', dict):
        self.fit(dataset_true, dataset_pred)
        return self, {}

    def c_predict(self, test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset], dict):
        test_dataset_pred = self.predict(test_dataset)
        return test_dataset_pred, {}


class CustomRejectOptionClassification(RejectOptionClassification, PostProcessAlgo):
    def __init__(self, unprivileged_groups, privileged_groups,
                 low_class_thresh=0.01, high_class_thresh=0.99,
                 num_class_thresh=100, num_ROC_margin=50,
                 metric_name="Statistical parity difference",
                 metric_ub=0.05, metric_lb=-0.05):
        super().__init__(unprivileged_groups=unprivileged_groups,
                         privileged_groups=privileged_groups,
                         low_class_thresh=low_class_thresh, high_class_thresh=high_class_thresh,
                         num_class_thresh=num_class_thresh, num_ROC_margin=num_ROC_margin,
                         metric_name=metric_name,
                         metric_ub=metric_ub, metric_lb=metric_lb)

    def c_fit(self, dataset_true, dataset_pred, **kwargs) -> ('PostProcessAlgo', dict):
        self.fit(dataset_true, dataset_pred)
        return self, {}

    def c_predict(self, test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset], dict):
        test_dataset_pred = self.predict(test_dataset)
        return test_dataset_pred, {}


class CustomDeterministicReranking(DeterministicReranking, PostProcessAlgo):
    def __init__(self, unprivileged_groups, privileged_groups):
        super().__init__(unprivileged_groups=unprivileged_groups,
                         privileged_groups=privileged_groups)

    def c_fit(self, dataset_true, dataset_pred, **kwargs) -> ('PostProcessAlgo', dict):
        self.fit(dataset_true)
        return self, {}

    def c_predict(self, test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset], dict):
        test_dataset_pred = self.predict(test_dataset)
        return test_dataset_pred, {}
