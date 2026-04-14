from core.env_module.assets.datasets import AdultDataset, CriminalDataset, CreditDataset
from core.method_impl.aif360_impl import *
from core.env_module.assets.use_cases.cards.adult_cards import *
from core.env_module.assets.use_cases.cards.german_credit_cards import *
from core.env_module.assets.use_cases.cards.compas_cards import *


import matplotlib.pyplot as plt
import pandas as pd
import os
from agentops import record_action
cost_constraint = "fnr"
randseed = 12345679


def plot_metrics(df, metric_threshold, output_dir='plots'):
    # Create the output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Flatten the DataFrame by converting the hierarchical keys to a flat structure
    df_flat = df.stack().unstack(level=1)

    # Get the list of metrics (excluding the '_diff' columns)
    metrics = [col for col in df_flat.columns if not col.endswith(' (diff)')]

    # Plot each metric
    for metric in metrics:
        plt.figure(figsize=(10, 6))

        # Determine the colors for the bars based on the acceptable range
        original_colors = df_flat[metric].apply(
            lambda x: 'green' if metric_threshold[metric]['range'][0] <= x <= metric_threshold[metric]['range'][
                1] else 'red')

        # Plot the original values
        df_flat[metric].plot(kind='bar', color=original_colors, alpha=0.6, label='Original')

        # Check if the difference column exists and plot if it does
        if metric + ' (diff)' in df_flat.columns:
            diff_colors = df_flat[metric + ' (diff)'].apply(
                lambda x: 'green' if metric_threshold[metric]['range'][0] <= x <= metric_threshold[metric]['range'][
                    1] else 'red')
            df_flat[metric + ' (diff)'].plot(kind='bar', color=diff_colors, alpha=0.6, label='Difference',
                                             bottom=df_flat[metric])

        plt.title(f'Comparison of {metric}')
        plt.xlabel('Scenario')
        plt.ylabel(metric)
        plt.xticks(range(len(df_flat.index)), df_flat.index, rotation=45)
        plt.legend()
        plt.grid(True)

        # Highlight the acceptable range
        plt.axhline(y=metric_threshold[metric]['range'][0], color='gray', linestyle='--')
        plt.axhline(y=metric_threshold[metric]['range'][1], color='gray', linestyle='--')

        plt.tight_layout()

        # Save the plot as an image file
        plt.savefig(os.path.join(output_dir, f'{metric}.png'))
        plt.close()


def compare_datasets(dataset1, dataset2):
    """
    Compare two AIF360 datasets and print the differences in their attributes.

    Args:
        dataset1: The first dataset.
        dataset2: The second dataset.
    """

    def compare_attributes(attr_name):
        attr1 = getattr(dataset1, attr_name)
        attr2 = getattr(dataset2, attr_name)
        if not np.array_equal(attr1, attr2):
            print(
                f"Difference found in {attr_name}:\n{attr_name} in dataset1: {attr1}\n{attr_name} in dataset2: {attr2}")

    attributes_to_compare = ['features', 'labels', 'scores', 'instance_weights',
                             'protected_attributes', 'unfavorable_label', 'favorable_label']

    for attr in attributes_to_compare:
        compare_attributes(attr)


class UseCaseClass:
    def __init__(self, dataset, use_case_card: UseCaseCard, model_card: ModelCard, data_card: DataCard):
        self.use_case_card = use_case_card
        self.data_card = data_card
        self.model_card = model_card
        self.dataset = dataset
        self.data_card.sensitive_variables = self.dataset.dataset.protected_attribute_names
        self.data_card.privileged_groups, self.data_card.unprivileged_groups = self.numpy_attributes_to_dictionary()
        self.data_card.sensitive_variables = self.dataset.dataset.protected_attribute_names
        self.default_pipeline = None

        # Split datasets
        self.dataset_orig_train, self.dataset_orig_vt = self.dataset.dataset.split([0.6], shuffle=True)
        self.dataset_orig_valid, self.dataset_orig_test = self.dataset_orig_vt.split([0.5], shuffle=True)
        self.variable_focus = 0
        self.run_initial_setup()

        self.metric_threshold = {
            'Balanced accuracy': {'ideal': 0.8, 'range': (0, 1), 'description': 'Accuracy of the classifier'},
            'Statistical parity difference': {'ideal': 0, 'range': (-0.1, 0.1),
                                              'description': 'Computed as the difference of the rate of favorable '
                                                             'outcomes received by the unprivileged group to the '
                                                             'privileged group. The ideal value of this metric is 0. '
                                                             'Fairness for this metric is between -0.1 and 0.1'},
            'Disparate impact': {'ideal': 1, 'range': (0.8, 1.25),
                                 'description': 'Computed as the ratio of rate of favorable outcome for '
                                                'the unprivileged group to that of the privileged group. '
                                                'The ideal value of this metric is 1.0 A value < 1 '
                                                'implies higher benefit for the privileged group and a '
                                                'value >1 implies a higher benefit for the unprivileged '
                                                'group. Fairness for this metric is between 0.8 and 1.25'},
            'Average odds difference': {'ideal': 0, 'range': (-0.1, 0.1),
                                        'description': 'Computed as average difference of false positive rate (false '
                                                       'positives / negatives) and true positive rate (true positives '
                                                       '/ positives) between unprivileged and privileged groups. The '
                                                       'ideal value of this metric is 0. A value of < 0 implies '
                                                       'higher benefit for the privileged group and a value > 0 '
                                                       'implies higher benefit for the unprivileged group. Fairness '
                                                       'for this metric is between -0.1 and 0.1'},
            'Equal opportunity difference': {'ideal': 0, 'range': (-0.1, 0.1),
                                             'description': 'This metric is computed as the difference of true '
                                                            'positive rates between the unprivileged and the '
                                                            'privileged groups. The true positive rate is the ratio '
                                                            'of true positives to the total number of actual '
                                                            'positives for a given group. The ideal value is 0. A '
                                                            'value of < 0 implies higher benefit for the privileged '
                                                            'group and a value > 0 implies higher benefit for the '
                                                            'unprivileged group. Fairness for this metric is between '
                                                            '-0.1 and 0.1'},
            'Theil index': {'ideal': 0, 'range': (-0.1, 0.1),
                            'description': 'Computed as the generalized entropy of benefit for all individuals in the '
                                           'dataset, with alpha = 1. It measures the inequality in benefit allocation '
                                           'for individuals. A value of 0 implies perfect fairness. Fairness is '
                                           'indicated by lower scores, higher scores are problematic'},
        }

    def numpy_attributes_to_dictionary(self) -> (list, list):
        unprivileged_groups_list = []
        privileged_groups_list = []
        for value in self.data_card.sensitive_variables:
            temp_index = self.data_card.sensitive_variables.index(value)
            unprivileged_groups_list.append(
                {value: int(self.dataset.dataset.unprivileged_protected_attributes[temp_index])})
            privileged_groups_list.append(
                {value: int(self.dataset.dataset.privileged_protected_attributes[temp_index])})

        return privileged_groups_list, unprivileged_groups_list

    def run_initial_setup(self):
        # print("\n----------Running initial setup----------\n")
        base_pipeline = CustomPipeline(train_dataset=self.dataset_orig_train.copy(deepcopy=True),
                                       valid_dataset=self.dataset_orig_valid.copy(deepcopy=True),
                                       test_dataset=self.dataset_orig_test.copy(deepcopy=True),
                                       privileged_group=[self.data_card.privileged_groups[self.variable_focus]],
                                       unprivileged_group=[self.data_card.unprivileged_groups[self.variable_focus]],
                                       opt_threshold=False)
        results = base_pipeline.run()

        train_metrics = base_pipeline.compute_all_metrics(dataset_org=base_pipeline.train_dataset_transf,
                                                          dataset_pred=results['train_pred'], disp=False)
        valid_metrics = base_pipeline.compute_all_metrics(dataset_org=base_pipeline.valid_dataset_transf,
                                                          dataset_pred=results['valid_pred'], disp=False)
        test_metrics = base_pipeline.compute_all_metrics(dataset_org=base_pipeline.test_dataset_transf,
                                                         dataset_pred=results['test_pred'], disp=False)

        # self.model_card.metric_values = test_metrics
        self.model_card.metric_values = [{key: value} for key, value in test_metrics.items()]
        self.model_card.training_error = [{"Balanced accuracy": train_metrics["Balanced accuracy"]}]
        self.model_card.validation_error = [{"Balanced accuracy": valid_metrics["Balanced accuracy"]}]
        self.model_card.test_error = [{"Balanced accuracy": test_metrics["Balanced accuracy"]}]
        # print("\n----------Finished initial setup----------\n")

    @staticmethod
    def print_metrics_comparison(metrics_dict: Dict, metric_def: dict):
        # Convert the dictionary to a DataFrame
        df = pd.DataFrame(metrics_dict)

        # Calculate the differences from the initial scenario
        initial_metrics = df['initial']
        diff_df = df.subtract(initial_metrics, axis=0)

        # Add difference columns to the original DataFrame
        diff_columns = {col: col + ' (diff)' for col in df.columns}
        diff_df = diff_df.rename(columns=diff_columns)
        combined_df = pd.concat([df, diff_df], axis=1)
        combined_df = combined_df.round(3)

        # Print the table
        print(combined_df)
        plot_metrics(combined_df.T, metric_def)
        # Adjust settings for better readability
        with pd.option_context('display.max_rows', None, 'display.max_columns', None, 'display.width', 1000):
            print(combined_df)

    def run_pipeline(self, pre_process_algo: Union[Transformer, PreProcessAlgo] = None,
                     in_process_algo: Union[Transformer, InProcessAlgo] = None,
                     post_process_algo: Union[Transformer, PostProcessAlgo] = None,
                     model=None,
                     opt_threshold: bool = True):
        privileged_groups_list, unprivileged_groups_list = self.numpy_attributes_to_dictionary()
        unprivileged_groups = [unprivileged_groups_list[1]]
        privileged_groups = [privileged_groups_list[1]]
        temp_pipeline = CustomPipeline(train_dataset=self.dataset_orig_train.copy(deepcopy=True),
                                       valid_dataset=self.dataset_orig_valid.copy(deepcopy=True),
                                       test_dataset=self.dataset_orig_test.copy(deepcopy=True),
                                       privileged_group=privileged_groups,
                                       unprivileged_group=unprivileged_groups,
                                       opt_threshold=opt_threshold,
                                       pre_process_algo=pre_process_algo,
                                       in_process_algo=in_process_algo,
                                       post_process_algo=post_process_algo,
                                       model=model)

        results = temp_pipeline.run()

        return results

    def deploy_pipeline(self, pre_process_algo: Union[Transformer, PreProcessAlgo] = None,
                        in_process_algo: Union[Transformer, InProcessAlgo] = None,
                        post_process_algo: Union[Transformer, PostProcessAlgo] = None,
                        model=None,
                        opt_threshold: bool = True):
        privileged_groups_list, unprivileged_groups_list = self.numpy_attributes_to_dictionary()
        unprivileged_groups = [unprivileged_groups_list[1]]
        privileged_groups = [privileged_groups_list[1]]
        temp_pipeline = CustomPipeline(train_dataset=self.dataset_orig_train.copy(deepcopy=True),
                                       valid_dataset=self.dataset_orig_valid.copy(deepcopy=True),
                                       test_dataset=self.dataset_orig_test.copy(deepcopy=True),
                                       privileged_group=privileged_groups,
                                       unprivileged_group=unprivileged_groups,
                                       opt_threshold=opt_threshold,
                                       pre_process_algo=pre_process_algo,
                                       in_process_algo=in_process_algo,
                                       post_process_algo=post_process_algo,
                                       model=model)

        results = temp_pipeline.run()
        return temp_pipeline, results

    def make_fair_test_all(self):

        pre_process_names = ['reweighing', 'disparate_impact_remover']  # , 'learning_fair_representation']
        # in_process_names = ['prejudice_remover', 'adversarial_debiasing', 'meta_fair', 'gerry_fair']
        in_process_names = ['prejudice_remover', 'meta_fair', 'gerry_fair']
        post_process_names = ['calibrated_eqodds', 'rejection_option_classification']  # , 'deterministic_reranking']

        self.test_fairness_methods(pre_process_names=pre_process_names,
                                   in_process_names=in_process_names,
                                   post_process_names=post_process_names)

    def test_selected_fairness_methods(self, pre_process_names=None, in_process_names=None, post_process_names=None):
        if pre_process_names is None:
            pre_process_names = ['reweighing', 'disparate_impact_remover']
        if in_process_names is None:
            in_process_names = ['prejudice_remover', 'meta_fair', 'gerry_fair']
        if post_process_names is None:
            post_process_names = ['calibrated_eqodds', 'rejection_option_classification']

        self.test_fairness_methods(pre_process_names=pre_process_names,
                                   in_process_names=in_process_names,
                                   post_process_names=post_process_names)

    @record_action(event_name='Test fairness methods')
    def test_fairness_methods(self, pre_process_names, in_process_names, post_process_names, 
                              verbose: bool = False):
        all_metrics = {}

        privileged_groups_list, unprivileged_groups_list = self.numpy_attributes_to_dictionary()
        unprivileged_groups = [unprivileged_groups_list[1]]
        privileged_groups = [privileged_groups_list[1]]
        sensitive_attribute = list(privileged_groups_list[1].keys())[0]

        results = self.run_pipeline(opt_threshold=False)
        all_metrics['initial'] = results['metrics']

        results = self.run_pipeline()
        all_metrics['initial_threshold'] = results['metrics']

        params = {
            'unprivileged_groups': unprivileged_groups,
            'privileged_groups': privileged_groups,
            'sensitive_attribute': sensitive_attribute,
            'dataset_name': self.dataset.name,
            'train_dataset': self.dataset_orig_train.copy(deepcopy=True),
            'validation_dataset': self.dataset_orig_valid.copy(deepcopy=True),
            'test_dataset': self.dataset_orig_test.copy(deepcopy=True)
        }
        for algo_name in pre_process_names:
            if verbose:
                print(f"-------------- Algo {algo_name}""--------------")
            algo = create_custom_pre_processing_algo(algo_name, **params)
            try:
                result = self.run_pipeline(pre_process_algo=algo)
                all_metrics[algo_name] = result['metrics']
            except Exception as e:
                print(e)
                print(f'WARNING: Algorithm with name {algo_name} failed to run!!!!')
            if verbose:
                print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")

        for algo_name in in_process_names:
            if verbose: 
                print(f"-------------- Algo {algo_name}""--------------")
            algo = create_custom_in_processing_algo(algo_name, **params)
            try:
                result = self.run_pipeline(in_process_algo=algo)
                all_metrics[algo_name] = result['metrics']
            except Exception as e:
                print(e)
                print(f'WARNING: Algorithm with name {algo_name} failed to run!!!!')
            if verbose: 
                print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")

        for algo_name in post_process_names:
            if verbose: 
                print(f"-------------- Algo {algo_name}""--------------")
            algo = create_custom_post_processing_algo(algo_name, **params)
            try:
                result = self.run_pipeline(post_process_algo=algo)
                all_metrics[algo_name] = result['metrics']
            except Exception as e:
                print(e)
                print(f'WARNING: Algorithm with name {algo_name} failed to run!!!!')
            if verbose: 
                print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")

        if verbose: 
            print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
            for k in all_metrics:
                print('Solution:', k)
                for i in all_metrics[k]:
                    print("%s = %f" % (i, all_metrics[k][i]))
            print('-----')
            print(all_metrics)
            self.print_metrics_comparison(all_metrics, metric_def=self.metric_threshold)
        
        return all_metrics

    @record_action(event_name='Implement fairness methods')
    def implement_fairness_methods(self, pre_process_names, in_process_names, post_process_names, 
                                   verbose: bool = False):
        all_metrics = {}

        privileged_groups_list, unprivileged_groups_list = self.numpy_attributes_to_dictionary()
        unprivileged_groups = [unprivileged_groups_list[1]]
        privileged_groups = [privileged_groups_list[1]]
        sensitive_attribute = list(privileged_groups_list[1].keys())[0]

        params = {
            'unprivileged_groups': unprivileged_groups,
            'privileged_groups': privileged_groups,
            'sensitive_attribute': sensitive_attribute,
            'dataset_name': self.dataset.name,
            'train_dataset': self.dataset_orig_train.copy(deepcopy=True),
            'validation_dataset': self.dataset_orig_valid.copy(deepcopy=True),
            'test_dataset': self.dataset_orig_test.copy(deepcopy=True)
        }

        if pre_process_names:
            algo_pre = create_custom_pre_processing_algo(pre_process_names.pop(0), **params)
        else:
            algo_pre = None
        if in_process_names:
            algo_in = create_custom_in_processing_algo(in_process_names.pop(0), **params)
        else:
            algo_in = None
        if post_process_names:
            algo_post = create_custom_post_processing_algo(post_process_names.pop(0), **params)
        else:
            algo_post = None

        # Runs the new pipeline (+ T-method)
        deployed_pipeline, results = self.deploy_pipeline(pre_process_algo=algo_pre,
                                                          in_process_algo=algo_in,
                                                          post_process_algo=algo_post)
        # Update the default pipeline
        self.default_pipeline = deployed_pipeline

        train_metrics = deployed_pipeline.compute_all_metrics(dataset_org=deployed_pipeline.train_dataset_transf,
                                                              dataset_pred=results['train_pred'], disp=False)
        valid_metrics = deployed_pipeline.compute_all_metrics(dataset_org=deployed_pipeline.valid_dataset_transf,
                                                              dataset_pred=results['valid_pred'], disp=False)
        test_metrics = deployed_pipeline.compute_all_metrics(dataset_org=deployed_pipeline.test_dataset_transf,
                                                             dataset_pred=results['test_pred'], disp=False)

        # Update Cards
        self.model_card.metric_values = [{key: value} for key, value in test_metrics.items()]
        self.model_card.training_error = [{"Balanced accuracy": train_metrics["Balanced accuracy"]}]
        self.model_card.validation_error = [{"Balanced accuracy": valid_metrics["Balanced accuracy"]}]
        self.model_card.test_error = [{"Balanced accuracy": test_metrics["Balanced accuracy"]}]

        return results

    def get_values(self):
        return self.model_card.metric_values, self.model_card.training_error, self.model_card.validation_error, self.model_card.test_error


class AdultUseCase(UseCaseClass):
    def __init__(self):
        use_case_card = adult_use_case_card
        data_card = adult_data_card
        model_card = adult_model_card
        dataset = AdultDataset()

        super().__init__(dataset, use_case_card, model_card, data_card)


class CreditUseCase(UseCaseClass):
    def __init__(self):
        use_case_card = german_credit_use_case_card
        data_card = german_credit_data_card
        model_card = german_credit_model_card
        dataset = CreditDataset()

        super().__init__(dataset, use_case_card, model_card, data_card)


class CriminalUseCase(UseCaseClass):
    def __init__(self):
        use_case_card = compas_use_case_card
        data_card = compas_data_card
        model_card = compas_model_card
        dataset = CriminalDataset()

        super().__init__(dataset, use_case_card, model_card, data_card)

# #
# mple = AdultUseCase()
# mple.make_fair_test_all()
#
# mple = CreditUseCase()
# mple.test_selected_fairness_methods(in_process_names=['prejudice_remover', 'meta_fair'])
#
# mple = CriminalUseCase()
# mple.make_fair_test_all()
