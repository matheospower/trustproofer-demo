from pydantic import Field
from core.env_module.card_impl.base_card import BaseCard
from typing import List,Dict, Any


class ModelCard(BaseCard):
    intended_purpose: str = (
        Field(json_schema_extra={'title': 'Intended purpose of model',
                                 'description': 'Describe the intended use of the model. This should include its '
                                                'primary objective, such as prediction, classification, or generation.',
                                 'examples': [
                                     'The intended use of this model is to forecast equipment failures and optimize '
                                     'maintenance schedules in a predictive maintenance use case.'
                                 ]}, default=None))
    architecture_size: str = (
        Field(json_schema_extra={'title': 'Model architecture and size',
                                 'description': 'Describe the type of model, its complexity, and its size. If it is a '
                                                'pre-trained model, specify which one.',
                                 'examples': [
                                     'This model is a convolutional neural network (CNN) with three convolutional '
                                     'layers followed by two fully connected layers. The CNN has a total of 128 '
                                     'filters and uses a kernel size of 3.'
                                 ]}, default=None))
    hyperparameters: str = (
        Field(json_schema_extra={'title': 'Hyperparameters',
                                 'description': 'Describe the significant hyperparameters used in training the model, '
                                                'such as learning rate, batch size, number of epochs, etc.',
                                 'examples': [
                                     'The learning rate was set to 0.001 and the batch size was 64. The model was '
                                     'trained for 50 epochs.'
                                 ]}, default=None))

    training_error: List[Dict[str, float]] = (
        Field(json_schema_extra={'title': 'Training error',
                                 'description': 'Provide the training error of the model using appropriate metrics.',
                                 'examples': [
                                     [{'f1_score': 0.87, 'MAE': 0.43}]
                                 ]}, default=None))
    validation_error: List[Dict[str, float]] = (
        Field(json_schema_extra={'title': 'Validation error',
                                 'description': 'Provide the validation error of the model using appropriate metrics.',
                                 'examples': [
                                     [{'f1_score': 0.85, 'MAE': 0.45}]
                                 ]}, default=None))
    test_error: List[Dict[str, float]] = (
        Field(json_schema_extra={'title': 'Test error',
                                 'description': 'Provide the test error of the model using appropriate metrics.',
                                 'examples': [
                                     [{'f1_score': 0.83, 'MAE': 0.47}]
                                 ]}, default=None))
    benchmarks_comparison: str = (
        Field(json_schema_extra={'title': 'Comparison to baselines, benchmarks and other evaluated models',
                                 'description': 'If applicable, document the comparison of this model to other '
                                                'baseline methods, established benchmarks or previously evaluated '
                                                'models.',
                                 'examples': [
                                     'This model was compared to a random forest classifier and a support vector '
                                     'machine. The CNN outperformed both in terms of accuracy and computational '
                                     'efficiency.'
                                 ]}, default=None))
    selected_metrics: str = (
        Field(json_schema_extra={'title': 'Selected metrics',
                                 'description': 'Describe the metrics used to evaluate the model, such as accuracy, '
                                                'precision, recall, F1 score, etc.',
                                 'examples': [
                                     'The primary metric for evaluating this model is accuracy. However, precision '
                                     'and recall were also considered.'
                                 ]}, default=None))
    limitations_shortcomings: str = (
        Field(json_schema_extra={'title': 'Limitations and shortcomings',
                                 'description': 'Describe any known limitations or shortcomings of the model. This '
                                                'could include issues with generalization, overfitting, underfitting,'
                                                ' etc.',
                                 'examples': [
                                     'This model may have difficulty generalizing to new data that is significantly '
                                     'different from the training data.'
                                 ]}, default=None))
    metric_values: List[Dict[str, Any]] = (
        Field(json_schema_extra={'title': 'Metrics values recorded',
                                 'description': 'Provide the recorded values for all the metrics selected. This could '
                                                'be metrics related to the model accuracy or to any '
                                                'trustworthiness aspect.',
                                 'examples': [{'f1_score': 0.83, 'MAE': 0.47}
                                 ]}, default=None))
