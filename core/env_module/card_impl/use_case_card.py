from pydantic import Field
import json
from core.env_module.card_impl.base_card import BaseCard


class UseCaseCard(BaseCard):
    use_case_summarization: str = (
        Field(json_schema_extra={'title': 'Use case summarization',
                                 'description': 'Short summary of the use case',
                                 'examples': ["Predictive maintenance uses machine learning to forecast equipment "
                                              "failures before they happen, reducing unplanned downtime "
                                              "and maintenance costs. For instance, General Electric (GE) implements "
                                              "this approach by collecting sensor data from machinery to monitor "
                                              "parameters like temperature and vibration. Machine learning models "
                                              "analyze this data to predict potential failures, allowing maintenance "
                                              "teams to address issues proactively. This proactive maintenance "
                                              "strategy not only enhances equipment reliability but also extends "
                                              "machinery lifespan and improves safety. By avoiding unexpected "
                                              "breakdowns and scheduling repairs during non-peak times, "
                                              "GE has significantly increased operational efficiency and reduced "
                                              "costs across its manufacturing plants."
                                              ]}, default=None))
    short_solution_summary: str = (
        Field(json_schema_extra={'title': 'Short solution summary',
                                 'description': 'Short summary of the proposed solution',
                                 'examples': ["Predictive maintenance leverages machine learning to forecast "
                                              "equipment failures, minimizing unplanned downtime and maintenance "
                                              "costs. For example, General Electric (GE) uses sensor data to monitor "
                                              "machinery conditions such as temperature and vibration. Machine "
                                              "learning models analyze this data to predict potential failures, "
                                              "enabling timely maintenance. This proactive strategy not only enhances "
                                              "equipment reliability and safety but also optimizes operational "
                                              "efficiency and reduces costs by preventing unexpected breakdowns and "
                                              "scheduling repairs during non-peak times."
                                              ]}, default=None))
    short_technical_challenges: str = (
        Field(json_schema_extra={'title': 'Technical challenges',
                                 'description': 'Short description of underlying '
                                                'technical challenges.',
                                 'examples': ["Data Collection and Quality: Gathering accurate and high-resolution "
                                              "sensor data consistently is challenging due to potential sensor "
                                              "malfunctions and noise in the data.",
                                              "Model Training: Developing and training machine learning models that "
                                              "can accurately predict failures involves selecting the right "
                                              "algorithms and handling imbalanced datasets.",
                                              "Security and Privacy: Protecting sensitive operational data from cyber "
                                              "threats and ensuring compliance with data privacy regulations."]},
              default=None))
    learning_problem_formulation: str = (
        Field(json_schema_extra={'title': 'Learning problem formulation',
                                 'description': 'Short formulation description of the '
                                                'learning problem.',
                                 'examples': ["The learning problem in predictive maintenance is to develop machine "
                                              "learning models that can accurately forecast equipment failures based "
                                              "on sensor data, enabling timely and proactive maintenance "
                                              "interventions."]}, default=None))

    current_disadvantages: str = (
        Field(json_schema_extra={'title': 'Current disadvantages',
                                 'description': 'Short  description of the '
                                                'current disadvantages.',
                                 'examples': ["The status quo of reactive maintenance, where repairs are made only "
                                              "after equipment failure, leads to increased downtime, "
                                              "higher maintenance costs, unexpected production halts, and potential "
                                              "safety hazards due to the lack of proactive issue detection and "
                                              "intervention."]}, default=None))
    integration: str = (
        Field(json_schema_extra={'title': 'Current workflow integration',
                                 'description': 'Short description of how the solution will be integrated into the '
                                                'current workflow.',
                                 'examples': [
                                     "Data Collection: Install IoT sensors on machinery to continuously monitor and "
                                     "collect operational data such as temperature, vibration, and pressure.",
                                     "Data Preprocessing: Implement data cleaning and normalization processes to "
                                     "prepare the sensor data for analysis.",
                                     "Maintenance Scheduling: Integrate predictive maintenance alerts into the "
                                     "existing maintenance management system to schedule timely repairs during "
                                     "non-peak production times.",
                                     "Feedback Loop: Incorporate feedback from maintenance activities to continuously "
                                     "update and improve the predictive models."]},
              default=None))

    intended_purpose: str = (
        Field(json_schema_extra={'title': 'Intended purpose of AI',
                                 'description': 'Short description documenting the intended '
                                                'purpose of AI usage.',
                                 'examples': [
                                     "The intended purpose of the AI in predictive maintenance is to analyze "
                                     "sensor data from machinery to forecast potential equipment failures, "
                                     "enabling proactive maintenance interventions. This approach aims to "
                                     "reduce unplanned downtime, optimize maintenance schedules, extend the "
                                     "lifespan of equipment, and enhance overall operational efficiency and "
                                     "safety within industrial environments."
                                 ]},
              default=None))
    data: str = (
        Field(json_schema_extra={'title': 'Data description',
                                 'description': 'Short description of the data and datasets used',
                                 'examples': [
                                     'Sensor Data: Continuous measurements from IoT sensors, including '
                                     'parameters like temperature, vibration, and pressure.',
                                     'Historical Maintenance Records: Logs detailing past maintenance '
                                     'activities, including dates, types of maintenance, and outcomes.',
                                     'Annotated Data: Labeled data indicating normal and failure conditions '
                                     'to train machine learning models accurately.']},
              default=None))


# print(json.dumps(UseCaseCard.model_json_schema(), indent=2))
# print(len(json.dumps(UseCaseCard.model_json_schema(), indent=2)))
# print(UseCaseCard.model_json_schema())
# print(UseCaseCard.model_json_schema().keys())
#
# mple = UseCaseCard(card_name='Testing Name',
#                    use_case_summarization='mple',
#                    short_solution_summary='mple2',
#                    short_technical_challenges='mple3',
#                    learning_problem_formulation='mple4',
#                    current_disadvantages='mple5',
#                    integration='mple6',
#                    intended_purpose='mple7',
#                    data='10')
# print(mple)
# # print(mple.model_json_schema())
# # print(type(mple.model_json_schema()))
# # print(mple.model_json_schema()['properties'].keys())
# # print(mple.model_json_schema()['properties']["use_case_summarization"].keys())
# # print(mple.model_json_schema()['properties']["use_case_summarization"])
# # print(mple.model_json_schema().keys())
# mple.save_to_json()
#
# kokkino = UseCaseCard()
# print(kokkino)
# kokkino.load_from_json(card_name=mple.card_name)
# print("-----")
# print(kokkino)
