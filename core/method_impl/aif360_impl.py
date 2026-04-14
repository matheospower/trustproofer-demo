from .in_methods import *
from .pre_methods import *
from .post_methods import *
from aif360.metrics import BinaryLabelDatasetMetric
from aif360.algorithms.preprocessing.optim_preproc_helpers.distortion_functions \
    import get_distortion_adult, get_distortion_german, get_distortion_compas
from aif360.algorithms.preprocessing.optim_preproc_helpers.opt_tools import OptTools
from typing import Dict
import tensorflow as tf
import numpy as np
from aif360.metrics import ClassificationMetric
from aif360.datasets import BinaryLabelDataset, StandardDataset, StructuredDataset
from typing import Union, List
from aif360.algorithms import Transformer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from collections import OrderedDict


class CustomPipeline:
    def __init__(self,
                 train_dataset: Union[StandardDataset, BinaryLabelDataset, StructuredDataset],
                 valid_dataset: Union[StandardDataset, BinaryLabelDataset, StructuredDataset],
                 test_dataset: Union[StandardDataset, BinaryLabelDataset, StructuredDataset],
                 privileged_group: List,
                 unprivileged_group: List,
                 pre_process_algo: Union[Transformer, PreProcessAlgo] = None,
                 in_process_algo: Union[Transformer, InProcessAlgo] = None,
                 post_process_algo: Union[Transformer, PostProcessAlgo] = None,
                 model=None,
                 opt_threshold: bool = True):
        self.train_dataset = train_dataset
        self.valid_dataset = valid_dataset
        self.test_dataset = test_dataset
        self.pre_process_algo = pre_process_algo
        self.in_process_algo = in_process_algo
        self.post_process_algo = post_process_algo
        self.privileged_group = privileged_group
        self.unprivileged_group = unprivileged_group
        self.opt_threshold = opt_threshold
        self.model = model
        self.train_dataset_transf = train_dataset
        self.valid_dataset_transf = valid_dataset
        self.test_dataset_transf = test_dataset
        self.params = {}
        self.predict_probabilities = True
        self.fav_idx = None
        self.class_thresh = 0.5

    def update_parameters(self, params_dict):
        """
        Update the parameters of an instance with values from a dictionary.

        :param self: An object instance to be updated
        :param params_dict: A dictionary where keys are parameter names and values are new parameter values
        """
        for key, value in params_dict.items():
            if hasattr(self, key):
                setattr(self, key, value)
            else:
                self.params[key] = value

    def run(self):
        results = {}
        train_orig = self.train_dataset.copy(deepcopy=True)
        valid_orig = self.valid_dataset.copy(deepcopy=True)
        test_orig = self.test_dataset.copy(deepcopy=True)

        scaler = StandardScaler()
        train_orig.features = scaler.fit_transform(train_orig.features)
        valid_orig.features = scaler.fit_transform(valid_orig.features)
        test_orig.features = scaler.fit_transform(test_orig.features)

        if self.pre_process_algo:
            self.pre_process_algo, params = self.pre_process_algo.c_fit(train_orig)
            self.update_parameters(params_dict=params)
            train_pre_transformed, valid_pre_transformed, test_pre_transformed, params = self.pre_process_algo.c_prepare(
                train_orig, valid_orig, test_orig)
            self.update_parameters(params_dict=params)
        else:
            train_pre_transformed, valid_pre_transformed, test_pre_transformed = train_orig, valid_orig, test_orig
        self.train_dataset_transf, self.valid_dataset_transf, self.test_dataset_transf = train_pre_transformed, valid_pre_transformed, test_pre_transformed

        params = self.train()
        self.update_parameters(params_dict=params)

        train_dataset_pred, valid_dataset_pred, test_dataset_pred = self.predict()

        del train_orig
        del valid_orig
        del test_orig

        results.update({
            'train_pred': train_dataset_pred,
            'valid_pred': valid_dataset_pred,
            'test_pred': test_dataset_pred
        })

        # compare_datasets(test_pred_copy, test_pred)
        results['metrics'] = self.compute_all_metrics(dataset_org=self.test_dataset_transf,
                                                      dataset_pred=test_dataset_pred)
        return results

    def train(self) -> dict:
        if self.model is None and self.in_process_algo is None:
            # raise ValueError('Both the model and the in processing algorithm cannot be None.')
            self.model = LogisticRegression()

        if self.in_process_algo:
            self.in_process_algo, params = self.in_process_algo.c_fit(
                self.train_dataset)  # params can return parameters to update, e.g. predict_probabilities
            params['fav_idx'] = 0
            self.update_parameters(params_dict=params)
            self.model = self.in_process_algo
        else:
            try:
                # sklearn classifier
                self.model = self.model.fit(self.train_dataset_transf.features,
                                            self.train_dataset_transf.labels.ravel(),
                                            **self.params)
                fav_idx = np.where(self.model.classes_ == self.train_dataset_transf.favorable_label)[0][0]
                params = {'fav_idx': fav_idx}
                self.update_parameters(params_dict=params)
            except Exception as e:
                raise ValueError('There was an error training the default model.')
        return params

    def predict(self, **kwargs):

        if self.predict_probabilities:
            y_train_pred_prob = self.model_agnostic_predict_proba(dataset=self.train_dataset_transf)
            y_valid_pred_prob = self.model_agnostic_predict_proba(dataset=self.valid_dataset_transf)
            y_test_pred_prob = self.model_agnostic_predict_proba(dataset=self.test_dataset_transf)

            # Make Prediction datasets
            train_dataset_pred = self.train_dataset_transf.copy(deepcopy=True)
            train_dataset_pred.scores = y_train_pred_prob[:, self.fav_idx].reshape(-1, 1)
            valid_dataset_pred = self.valid_dataset_transf.copy(deepcopy=True)
            valid_dataset_pred.scores = y_valid_pred_prob[:, self.fav_idx].reshape(-1, 1)
            test_dataset_pred = self.test_dataset_transf.copy(deepcopy=True)
            test_dataset_pred.scores = y_test_pred_prob[:, self.fav_idx].reshape(-1, 1)

            self.find_optimal_threshold(valid_pred=valid_dataset_pred)

            self.set_labels_based_on_threshold(train_dataset_pred, y_train_pred_prob[:, self.fav_idx])
            self.set_labels_based_on_threshold(valid_dataset_pred, y_valid_pred_prob[:, self.fav_idx])
            self.set_labels_based_on_threshold(test_dataset_pred, y_test_pred_prob[:, self.fav_idx])
        else:
            y_train_pred_prob = self.model_agnostic_predict(dataset=self.train_dataset_transf)
            y_valid_pred_prob = self.model_agnostic_predict(dataset=self.valid_dataset_transf)
            y_test_pred_prob = self.model_agnostic_predict(dataset=self.test_dataset_transf)

            # Make Prediction datasets
            train_dataset_pred = self.train_dataset_transf.copy(deepcopy=True)
            train_dataset_pred.scores = y_train_pred_prob.reshape(-1, 1)
            valid_dataset_pred = self.valid_dataset_transf.copy(deepcopy=True)
            valid_dataset_pred.scores = y_valid_pred_prob.reshape(-1, 1)
            test_dataset_pred = self.test_dataset_transf.copy(deepcopy=True)
            test_dataset_pred.scores = y_test_pred_prob.reshape(-1, 1)

        if self.post_process_algo:
            test_dataset_pred = self.post_process(valid_dataset_pred, test_dataset_pred)

        return train_dataset_pred, valid_dataset_pred, test_dataset_pred

    def post_process(self, valid_dataset_pred, test_dataset_pred):
        self.post_process_algo, params = self.post_process_algo.c_fit(self.valid_dataset_transf, valid_dataset_pred)
        self.update_parameters(params)
        test_dataset_pred, params = self.post_process_algo.c_predict(test_dataset_pred)
        return test_dataset_pred

    def model_agnostic_predict_proba(self, dataset):
        try:
            # sklearn classifier
            y_pred_prob = self.model.predict_proba(dataset.features)
        except AttributeError:
            # aif360 inprocessing algorithm
            y_pred_prob = self.model.predict(dataset).scores  # TODO change to custom function
        return y_pred_prob

    def model_agnostic_predict(self, dataset):
        try:
            # sklearn classifier
            y_val_pred_prob = self.model.predict(dataset.features)
        except AttributeError:
            # aif360 inprocessing algorithm
            y_val_pred_prob = self.model.predict(dataset).labels
        return y_val_pred_prob

    def set_labels_based_on_threshold(self, dataset, pred_probs):
        """
        Sets labels for the given dataset based on the classification threshold.

        Args:
            dataset (Dataset): The dataset to update labels.
            pred_probs (ndarray): The predicted probabilities or labels.
        """
        y_pred = np.zeros_like(dataset.labels)
        y_pred[pred_probs >= self.class_thresh] = dataset.favorable_label
        y_pred[~(pred_probs >= self.class_thresh)] = dataset.unfavorable_label
        dataset.labels = y_pred
        return dataset

    def find_optimal_threshold(self, valid_pred):
        """
        Finds the optimal classification threshold based on balanced accuracy using the validation dataset.
        """
        valid_dataset = self.valid_dataset_transf
        num_thresh = 100
        ba_arr = np.zeros(num_thresh)
        class_thresh_arr = np.linspace(0.01, 0.99, num_thresh)

        for idx, class_thresh in enumerate(class_thresh_arr):
            fav_inds = valid_pred.scores > class_thresh
            valid_pred.labels[fav_inds] = valid_pred.favorable_label
            valid_pred.labels[~fav_inds] = valid_pred.unfavorable_label

            classified_metric_orig_valid = ClassificationMetric(valid_dataset,
                                                                valid_pred,
                                                                unprivileged_groups=self.unprivileged_group,
                                                                privileged_groups=self.privileged_group)

            ba_arr[idx] = 0.5 * (classified_metric_orig_valid.true_positive_rate()
                                 + classified_metric_orig_valid.true_negative_rate())

        best_ind = np.where(ba_arr == np.max(ba_arr))[0][0]
        best_class_thresh = class_thresh_arr[best_ind]
        # recently commented
        # print("Best balanced accuracy (no fairness constraints) = %.4f" % np.max(ba_arr))
        # print("Optimal classification threshold (no fairness constraints) = %.4f" % best_class_thresh)
        self.class_thresh = best_class_thresh

    def compute_all_metrics(self, dataset_org, dataset_pred,
                            disp=False):
        """ Compute the key metrics """
        # classified_metric_pred = ClassificationMetric(self.test_dataset_transf,
        classified_metric_pred = ClassificationMetric(dataset_org,
                                                      dataset_pred,
                                                      unprivileged_groups=self.unprivileged_group,
                                                      privileged_groups=self.privileged_group)
        metrics = OrderedDict()
        metrics["Balanced accuracy"] = 0.5 * (classified_metric_pred.true_positive_rate() +
                                              classified_metric_pred.true_negative_rate())
        metrics["Statistical parity difference"] = classified_metric_pred.statistical_parity_difference()
        metrics["Disparate impact"] = classified_metric_pred.disparate_impact()
        metrics["Average odds difference"] = classified_metric_pred.average_odds_difference()
        metrics["Equal opportunity difference"] = classified_metric_pred.equal_opportunity_difference()
        metrics["Theil index"] = classified_metric_pred.theil_index()

        if disp:
            for k in metrics:
                print("%s = %.4f" % (k, metrics[k]))

        return metrics


def compute_metric(metric_instance: BinaryLabelDatasetMetric, metric_function_name: str):
    """
    Compute the specified metric for the given metric instance.

    :param metric_instance: Instance of BinaryLabelDatasetMetric
    :param metric_function_name: Name of the metric function to execute (as a string)
    :return: Result of the metric function
    """
    # Get the metric function from the metric_instance using getattr
    metric_function = getattr(metric_instance, metric_function_name)

    # Execute the metric function
    return metric_function()


def create_custom_pre_processing_algo(algo_name: str,
                                      dataset_name: str,
                                      unprivileged_groups: List[Dict],
                                      privileged_groups: List[Dict],
                                      **kwargs):
    if dataset_name == 'adult':
        distortion = get_distortion_adult
    elif dataset_name == 'german':
        distortion = get_distortion_german
    elif dataset_name == 'compas':
        distortion = get_distortion_compas
    else:
        raise ValueError("Invalid dataset name. Accepted values are 'adult', 'german', and 'compas'."
                         " You gave: " + str(dataset_name))
    args = {}
    if algo_name == 'optimpreproc':
        optim_options = {
            "distortion_fun": distortion,
            "epsilon": 0.05,
            "clist": [0.99, 1.99, 2.99],
            "dlist": [.1, 0.05, 0]
        }
        algo = CustomOptimPreproc(OptTools, optim_options,
                                  unprivileged_groups=unprivileged_groups,
                                  privileged_groups=privileged_groups)
    elif algo_name == 'reweighing':
        # https://github.com/Trusted-AI/AIF360/blob/main/examples/demo_reweighing_preproc.ipynb
        algo = CustomReweighing(unprivileged_groups=unprivileged_groups,
                                privileged_groups=privileged_groups)
    elif algo_name == 'disparate_impact_remover':
        # https://github.com/Trusted-AI/AIF360/blob/main/examples/demo_disparate_impact_remover.ipynb
        sensitive_var = list(unprivileged_groups[0].keys())[0]
        algo = CustomDisparateImpactRemover(sensitive_attribute=sensitive_var, repair_level=1)
    elif algo_name == 'learning_fair_representation':
        # https://github.com/Trusted-AI/AIF360/blob/main/examples/demo_lfr.ipynb
        algo = CustomLFR(unprivileged_groups=unprivileged_groups,
                         privileged_groups=privileged_groups,
                         # k=10, Ax=0.1, Ay=5, Az=0,
                         verbose=1, seed=4217
                         )

    else:
        raise ValueError(f"Invalid algorithm name. Given name is {algo_name}. Accepted value is 'optimpreproc',"
                         f" 'reweighing, 'disparate_impact_remover' or 'learning_fair_representation'.")

    return algo


def create_custom_in_processing_algo(algo_name: str,
                                     unprivileged_groups: List[Dict],
                                     privileged_groups: List[Dict],
                                     sensitive_attribute: str,
                                     **kwargs):
    cost_constraint = "fnr"  # "fnr", "fpr", "weighted" # TODO: explore all options at optimization
    if algo_name == 'prejudice_remover':
        # https://github.com/Trusted-AI/AIF360/blob/main/examples/tutorial_medical_expenditure.ipynb
        algo = CustomPrejudiceRemover(eta=25, sensitive_attr=sensitive_attribute)
    elif algo_name == 'adversarial_debiasing':
        model_params = {'classifier_num_hidden_units': 200,
                        'num_epochs': 20,
                        'batch_size': 128,
                        'adversary_loss_weight': 0.1,
                        'debias': True,
                        'seed': 1234,
                        }
        tf.compat.v1.disable_eager_execution()
        sess = tf.compat.v1.Session()
        algo = CustomAdversarialDebiasing(scope_name='debiased_classifier',
                                          sess=sess,
                                          privileged_groups=privileged_groups,
                                          unprivileged_groups=unprivileged_groups,
                                          **model_params)
    elif algo_name == 'meta_fair':
        # tau
        algo = CustomMetaFairClassifier(tau=0.7, sensitive_attr=sensitive_attribute, type="fdr")
    elif algo_name == 'gerry_fair':
        # Reosurces: https://github.com/haas-christian/AIF360-GridSearchReductionFix/blob/master/examples/demo_gerryfair.ipynb
        # TODO you can pass a different predictor and to like a grid search?
        C = 100
        print_flag = False
        gamma = .005
        max_iterations = 50
        algo = CustomGerryFairClassifier(C=C, printflag=print_flag, gamma=gamma, fairness_def='FP',
                                         max_iters=max_iterations, heatmapflag=False)


    else:
        raise ValueError(f"Invalid algorithm name. Given name is {algo_name}. Accepted value is 'prejudice_remover',"
                         f" 'adversarial_debiasing', 'meta_fair' or 'gerry_fair'.")

    return algo


def create_custom_post_processing_algo(algo_name: str,
                                       unprivileged_groups: List[Dict],
                                       privileged_groups: List[Dict],
                                       **kwargs):
    randseed = 12345679

    cost_constraint = "fnr"  # "fnr", "fpr", "weighted" # TODO: explore all options at optimization
    if algo_name == 'calibrated_eqodds':
        # https://github.com/Trusted-AI/AIF360/blob/main/examples/demo_calibrated_eqodds_postprocessing.ipynb
        algo = CustomCalibratedEqOddsPostprocessing(privileged_groups=privileged_groups,
                                                    unprivileged_groups=unprivileged_groups,
                                                    cost_constraint=cost_constraint,
                                                    seed=randseed)
    elif algo_name == 'rejection_option_classification':
        algo = CustomRejectOptionClassification(privileged_groups=privileged_groups,
                                                unprivileged_groups=unprivileged_groups)
    # elif algo_name == 'deterministic_reranking':
    #     algo = CustomDeterministicReranking(privileged_groups=privileged_groups,
    #                                   unprivileged_groups=unprivileged_groups)
    else:
        raise ValueError(f"Invalid algorithm name. Given name is {algo_name}. Accepted value is 'calibrated_eqodds',"
                         f" 'rejection_option_classification'.")

    return algo
