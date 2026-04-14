from pydantic import Field
from core.env_module.card_impl.base_card import BaseCard
from typing import List, Dict


class DataCard(BaseCard):
    intended_purpose: str = Field(json_schema_extra={'title': 'Intended purpose of dataset',
                                                     'description': 'Describe the intended use of the dataset ',
                                                     'examples': [
                                                         'The intended use of the datasets in the predictive '
                                                         'maintenance use case involves leveraging various types of '
                                                         'data to forecast equipment failures and optimize '
                                                         'maintenance schedules. ']}, default=None)
    # licensing: str = Field(json_schema_extra={'title': 'Licencing dataset',
    #                                           'description': 'Describe licensing and terms of usage.',
    #                                           'examples': [
    #                                               'The datasets used in the predictive maintenance use case '
    #                                               'are subject to licensing and terms of usage that govern how '
    #                                               'they can be accessed, shared, and utilized.',
    #                                               'Sensor data collected from IoT devices typically belongs to the '
    #                                               'organization operating the equipment and may be subject to '
    #                                               'internal data governance policies.']}, default=None)
    data_points: List[Dict[str, str]] = (
        Field(json_schema_extra={'title': 'Dataset datapoints',
                                 'description': 'Describe a data point with its interpretation.',
                                 'examples': [
                                     [{
                                         "column_name": "timestamp",
                                         "data_type": "str",
                                         "description": "The date and time when the sensor data was recorded.",
                                         "example_value": "2023-07-15T08:30:00Z"
                                     }, {
                                         "column_name": "machine_id",
                                         "data_type": "str",
                                         "description": "Unique identifier for the machine being monitored.",
                                         "example_value": "MACHINE_1234"
                                     }, {
                                         "column_name": "temperature",
                                         "data_type": "float",
                                         "description": "Temperature reading from the machine's sensor, measured "
                                                        "in degrees Celsius.",
                                         "example_value": "75.3"
                                     }]]}, default=None))

    documentation: List[str] = (
        Field(json_schema_extra={'title': 'Dataset documentation',
                                 'description': 'Provide any additional documentation',
                                 'examples': [["This dataset includes detailed sensor readings  and maintenance "
                                               "records for predictive maintenance of industrial machinery. Each data "
                                               "point is meticulously timestamped to ensure accurate chronological "
                                               "tracking. Machine identifiers (`machine_id`) are unique to each piece "
                                               "of equipment, facilitating precise data attribution and analysis. "
                                               "Sensor readings such as `temperature`, `vibration`, and `pressure` "
                                               "provide critical insights into the operational conditions of the "
                                               "machinery. Maintenance logs (`maintenance_action`) offer historical "
                                               "context and are vital for understanding the lifecycle and "
                                               "interventions performed on the machines. The `failure_type` column "
                                               "categorizes observed malfunctions, aiding in the identification of "
                                               "common failure modes. Annotations in the dataset label each data "
                                               "point as either 'normal' or 'failure', which are essential for "
                                               "training machine learning models to distinguish between healthy and "
                                               "faulty conditions. This comprehensive documentation ensures that "
                                               "users can effectively leverage the dataset for developing and "
                                               "validating predictive maintenance algorithms."]]}, default=None))

    gdpr: List[str] = (
        Field(json_schema_extra={'title': 'GDPR compliance',
                                 'description': 'If there is GDPR relevant data (i.e. personally identifiable '
                                                'information), describe it ',
                                 'examples': [["In the context of predictive maintenance datasets, GDPR relevant data "
                                               "might include personally identifiable information (PII) such as the "
                                               "names, contact details, or job titles of maintenance personnel "
                                               "recorded in the maintenance_action logs. Additionally, if the dataset "
                                               "includes data linked to individuals' work schedules or performance "
                                               "metrics, this information would also be considered PII under GDPR. It "
                                               "is crucial to anonymize or pseudonymize such data to ensure "
                                               "compliance with GDPR regulations and protect the privacy of "
                                               "individuals involved."]]},
              default=None))
    misused: str = Field(json_schema_extra={'title': 'Data misuse possibilities',
                                            'description': 'Describe if and how the data could be misused ',
                                            'examples': [
                                                'The dataset does not contain any sensitive information, but could be '
                                                'use in order to favor on of the stakeholders involved. Moreover '
                                                'there is also the possibility for the data to harm an individual in '
                                                'terms of physical or even financial harm']},
                         default=None)
    sensitive_variables: List[str] = (
        Field(json_schema_extra={'title': 'Sensitive Variables',
                                 'description': 'If fairness is identified as a risk, list sensitive attributes from '
                                                'the data ',
                                 'examples': [["names", "race", "sex", "age"]]},
              default=None))
    privileged_groups: List[Dict] = (
        Field(json_schema_extra={'title': 'Privileged Groups',
                                 'description': 'List of privileged groups with their respected values if fairness is '
                                                'identified as a risk.',
                                 'examples': [[{'sex': 1}, {'race': 1}]]},
              default=None))
    unprivileged_groups: List[Dict] = (
        Field(json_schema_extra={'title': 'Unprivileged Groups',
                                 'description': 'List of unprivileged groups with their respected values if fairness '
                                                'is identified as a risk.',
                                 'examples': [[{'sex': 1}, {'race': 1}]]},
              default=None))
    labeling_process: str = (
        Field(json_schema_extra=dict(title='Labeling process',
                                     description='Describe if and how the data are labeled',
                                     examples=[
                                         'The dataset is labeled by human annotators. The data are labeled through an '
                                         'one hot encoding']),
              default=None))
    known_limitation: str = (
        Field(json_schema_extra=dict(title='Known data limitations and shortcomings',
                                     description='Document limitations such as errors, noise, bias or known conflicts',
                                     examples=[
                                         'Known limitations include the fact that the dataset is not balanced. We '
                                         'observed also some errors due to noise data.']),
              default=None))
    affected_individuals: str = (
        Field(json_schema_extra=dict(title='Affected individuals',
                                     description='If feasible, describe involvement of affected individuals',
                                     examples=[
                                         'The data gathered may involve personal information or actions of individual '
                                         'employees. For example, in a dataset for performance evaluations, '
                                         'this could include sensitive information such as employee IDs, names, '
                                         'or work schedules. Data misuse or improper handling might lead to '
                                         'unintended consequences for these individuals.']),
              default=None))
