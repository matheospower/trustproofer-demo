from aif360.algorithms.inprocessing.adversarial_debiasing import AdversarialDebiasing
from aif360.algorithms.inprocessing import PrejudiceRemover
from aif360.algorithms.inprocessing import MetaFairClassifier
from aif360.algorithms.inprocessing import GerryFairClassifier
from aif360.datasets import BinaryLabelDataset, StandardDataset
from typing import Union
from sklearn import linear_model
from abc import ABC, abstractmethod




class InProcessAlgo(ABC):
    @abstractmethod
    def c_fit(self, *args, **kwargs) -> ('InProcessAlgo', dict):
        """

        :param kwargs:
        :return:

        Notes:

        Return:
            - dict with parameters to update (predict_proba, fav_idx)
        """
        pass

    @abstractmethod
    def c_predict(self, train_dataset: Union[StandardDataset, BinaryLabelDataset],
                  valid_dataset: Union[StandardDataset, BinaryLabelDataset],
                  test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) \
            -> (Union[StandardDataset, BinaryLabelDataset],
                Union[StandardDataset, BinaryLabelDataset],
                Union[StandardDataset, BinaryLabelDataset], dict):
        pass





class CustomPrejudiceRemover(PrejudiceRemover, InProcessAlgo):
    def __init__(self, eta=1.0, sensitive_attr="", class_attr=""):
        super().__init__(eta=eta, sensitive_attr=sensitive_attr, class_attr=class_attr)

    def c_fit(self, dataset, **kwargs) -> ('InProcessAlgo', dict):
        self.fit(dataset)

        return self, {}

    def c_predict(self, train_dataset: Union[StandardDataset, BinaryLabelDataset],
                  valid_dataset: Union[StandardDataset, BinaryLabelDataset],
                  test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset], dict):
        train_dataset_pred = self.predict(train_dataset)
        valid_dataset_pred = self.predict(valid_dataset)
        test_dataset_pred = self.predict(test_dataset)

        return train_dataset_pred, valid_dataset_pred, test_dataset_pred, {}


class CustomMetaFairClassifier(MetaFairClassifier, InProcessAlgo):
    def __init__(self, tau=0.8, sensitive_attr="", type="fdr", seed=None):
        super().__init__(tau=tau, sensitive_attr=sensitive_attr, type=type, seed=seed)

    def c_fit(self, dataset, **kwargs) -> ('InProcessAlgo', dict):
        self.fit(dataset)

        return self, {}

    def c_predict(self, train_dataset: Union[StandardDataset, BinaryLabelDataset],
                  valid_dataset: Union[StandardDataset, BinaryLabelDataset],
                  test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset], dict):
        train_dataset_pred = self.predict(train_dataset)
        valid_dataset_pred = self.predict(valid_dataset)
        test_dataset_pred = self.predict(test_dataset)

        return train_dataset_pred, valid_dataset_pred, test_dataset_pred, {}


class CustomGerryFairClassifier(GerryFairClassifier, InProcessAlgo):
    def __init__(self, C=10, printflag=False, heatmapflag=False,
                 heatmap_iter=10, heatmap_path='.', max_iters=10, gamma=0.01,
                 fairness_def='FP', predictor=linear_model.LinearRegression()):
        super().__init__(C=C, printflag=printflag, heatmapflag=heatmapflag,
                         heatmap_iter=heatmap_iter, heatmap_path=heatmap_path, max_iters=max_iters, gamma=gamma,
                         fairness_def=fairness_def, predictor=predictor)

    def c_fit(self, dataset, **kwargs) -> ('InProcessAlgo', dict):
        self.fit(dataset=dataset)
        return self, {}

    def c_predict(self, train_dataset: Union[StandardDataset, BinaryLabelDataset],
                  valid_dataset: Union[StandardDataset, BinaryLabelDataset],
                  test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset], dict):
        # Can add threshold in params
        train_dataset_pred = self.predict(train_dataset)
        valid_dataset_pred = self.predict(valid_dataset)
        test_dataset_pred = self.predict(test_dataset)

        return train_dataset_pred, valid_dataset_pred, test_dataset_pred, {}


class CustomAdversarialDebiasing(AdversarialDebiasing, InProcessAlgo):
    def __init__(self, unprivileged_groups,
                 privileged_groups,
                 scope_name,
                 sess,
                 seed=None,
                 adversary_loss_weight=0.1,
                 num_epochs=50,
                 batch_size=128,
                 classifier_num_hidden_units=200,
                 debias=True):
        super().__init__(unprivileged_groups,
                         privileged_groups,
                         scope_name,
                         sess,
                         seed=seed,
                         adversary_loss_weight=adversary_loss_weight,
                         num_epochs=num_epochs,
                         batch_size=batch_size,
                         classifier_num_hidden_units=classifier_num_hidden_units,
                         debias=debias)

    def c_fit(self, dataset, **kwargs) -> ('InProcessAlgo', dict):
        self.fit(dataset)
        return self, {}

    def c_predict(self, train_dataset: Union[StandardDataset, BinaryLabelDataset],
                  valid_dataset: Union[StandardDataset, BinaryLabelDataset],
                  test_dataset: Union[StandardDataset, BinaryLabelDataset], **kwargs) -> (
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset],
            Union[StandardDataset, BinaryLabelDataset], dict):
        train_dataset_pred = self.predict(train_dataset)
        valid_dataset_pred = self.predict(valid_dataset)
        test_dataset_pred = self.predict(test_dataset)

        return train_dataset_pred, valid_dataset_pred, test_dataset_pred, {}