from core.env_module.card_impl.model_card import ModelCard
from core.env_module.card_impl.data_card import DataCard
from core.env_module.card_impl.use_case_card import UseCaseCard


adult_use_case_card = UseCaseCard(
    card_name="Adult Income Prediction Use case card",
    use_case_summarization="As a bank, we want to predict whether a potential customer earns more than $50,"
                           "000 a year. By analyzing factors such as their age, education, occupation, "
                           "and marital status, we can better understand their financial situation. This "
                           "prediction helps us tailor our financial products and services, such as loans and "
                           "credit cards, to meet their needs more effectively.",
    short_solution_summary="To address this use case, we implement a predictive model that uses personal and "
                           "demographic data to estimate whether an individual earns more than $50,"
                           "000 annually. By analyzing key factors like age, education, occupation, "
                           "and marital status, the model helps us identify high-income individuals. This "
                           "enables the bank to customize and target financial products and services, "
                           "enhancing customer satisfaction and optimizing resource allocation.",
    short_technical_challenges="There are several technical challenges in developing this predictive model. "
                               "First, the quality and completeness of the data can affect the model's "
                               "accuracy. Handling missing or incorrect data is crucial. Second, ensuring the "
                               "model is unbiased and fair is important to avoid discriminatory predictions. "
                               "Third, selecting the right features and preprocessing the data appropriately "
                               "can be complex. Finally, continuously updating and maintaining the model to "
                               "adapt to changing patterns in the data is necessary for long-term accuracy "
                               "and reliability.",
    learning_problem_formulation="The learning problem formulation involves creating a classification model "
                                 "to predict whether an individual's income exceeds $50,000 per year. We use "
                                 "supervised learning, where the model is trained on a labeled dataset "
                                 "containing various features such as age, education, occupation, and marital "
                                 "status. The goal is to learn patterns and relationships within this data "
                                 "that can accurately classify new, unseen individuals into either the '>50K' "
                                 "or '<=50K' income category.",
    current_disadvantages="The current disadvantages of the model include potential biases in the data, "
                          "which could lead to unfair predictions. Additionally, the model's accuracy depends "
                          "heavily on the quality and completeness of the data, and any missing or incorrect "
                          "information can reduce its reliability. Another disadvantage is that the model may "
                          "not adapt well to changing economic conditions or demographic shifts without "
                          "regular updates and maintenance. Finally, ensuring the model's decisions are "
                          "interpretable and transparent can be challenging, making it harder to explain "
                          "predictions to customers.",
    integration="The solution will be integrated into the current workflow by incorporating the predictive "
                "model into the bank's customer evaluation process. When a potential customer applies for a "
                "financial product, their personal and demographic information will be input into the model. "
                "The model will then predict their income category, helping bank staff make more informed "
                "decisions about loan approvals, credit limits, and personalized offers. This integration "
                "will streamline the assessment process, enhance decision-making accuracy, and improve "
                "customer targeting for financial products and services.",
    intended_purpose="The intended purpose of using AI in this context is to enhance the bank's ability to "
                     "predict a customer's income level. By leveraging AI, the bank can more accurately "
                     "assess financial risk, personalize product offerings, and improve customer service. "
                     "This helps in making better-informed decisions regarding loans, credit limits, "
                     "and other financial products, ultimately leading to increased efficiency and customer "
                     "satisfaction.",
    data="The data used for this solution comes from the Adult Income dataset, which includes personal and "
         "demographic information about individuals. Key features in the dataset include age, "
         "education level, occupation, marital status, work hours per week, and other relevant attributes. "
         "This dataset provides labeled examples indicating whether each individual's income is greater than "
         "$50,000 per year. By analyzing these features, the model learns to make accurate income predictions "
         "for new individuals based on similar characteristics."
)

adult_data_card = DataCard(
    card_name='Adult Income Prediction Data card',
    intended_purpose="The intended use of the Adult Income dataset is to train a predictive model that can "
                     "estimate whether an individual's annual income exceeds $50,000. By analyzing the "
                     "various personal and demographic attributes provided in the dataset, the model learns "
                     "to identify patterns and relationships that influence income levels. This trained model "
                     "can then be applied to new, unseen data to predict the income category of potential "
                     "bank customers, thereby aiding in the customization and targeting of financial products "
                     "and services.",
    data_points=[
        {
            "column_name": "age",
            "data_type": "int",
            "description": "The age of the individual.",
            "example_value": "37"
        },
        {
            "column_name": "workclass",
            "data_type": "str",
            "description": "The type of employment of the individual.",
            "example_value": "Private"
        },
        {
            "column_name": "education",
            "data_type": "str",
            "description": "The highest level of education attained by the individual.",
            "example_value": "Bachelors"
        },
        {
            "column_name": "marital_status",
            "data_type": "str",
            "description": "The marital status of the individual.",
            "example_value": "Married-civ-spouse"
        },
        {
            "column_name": "occupation",
            "data_type": "str",
            "description": "The type of occupation the individual is engaged in.",
            "example_value": "Prof-specialty"
        },
        {
            "column_name": "relationship",
            "data_type": "str",
            "description": "The individual's family relationship status.",
            "example_value": "Husband"
        },
        {
            "column_name": "race",
            "data_type": "str",
            "description": "The race of the individual.",
            "example_value": "White"
        },
        {
            "column_name": "sex",
            "data_type": "str",
            "description": "The gender of the individual.",
            "example_value": "Male"
        },
        {
            "column_name": "capital_gain",
            "data_type": "int",
            "description": "Income from investment sources apart from wages/salary.",
            "example_value": "0"
        },
        {
            "column_name": "capital_loss",
            "data_type": "int",
            "description": "Losses from investment sources apart from wages/salary.",
            "example_value": "0"
        },
        {
            "column_name": "hours_per_week",
            "data_type": "int",
            "description": "The number of hours the individual works per week.",
            "example_value": "40"
        },
        {
            "column_name": "native_country",
            "data_type": "str",
            "description": "The country of birth of the individual.",
            "example_value": "United-States"
        },
        {
            "column_name": "income",
            "data_type": "str",
            "description": "The income category of the individual (target variable).",
            "example_value": ">50K"
        }
    ],
    documentation=[''],
    gdpr=["The Adult Income dataset contains several attributes that could be considered personally "
          "identifiable information (PII) and therefore relevant to GDPR (General Data Protection Regulation) "
          "compliance. Although the dataset does not contain direct identifiers such as names, addresses, "
          "or identification numbers, the combination of these attributes can potentially be used to identify "
          "individuals, especially when cross-referenced with other data sources. Therefore, careful handling, "
          "anonymization, or pseudonymization of this data is essential to comply with GDPR requirements and "
          "to protect individuals' privacy. "],
    misused="In the context of the bank use case, the data could be misused in several ways. If the data were "
            "to fall into the wrong hands, it could be used to profile and discriminate against individuals "
            "based on their demographic characteristics, such as age, race, or marital status. This profiling "
            "could lead to unfair treatment in lending decisions, where certain groups might be unjustly "
            "denied loans or offered less favorable terms. Additionally, the data could be exploited to make "
            "biased marketing decisions, targeting or excluding individuals from certain financial products "
            "based on their predicted income or personal attributes. Such misuse not only violates ethical "
            "standards but also legal regulations like GDPR, which aim to protect individuals' privacy and "
            "prevent discrimination. Furthermore, if the data were not properly anonymized, it could be "
            "linked with other datasets to re-identify individuals, leading to potential breaches of "
            "confidentiality and trust. Ensuring robust data protection measures and ethical usage policies "
            "is crucial to prevent such misuse.",
    labeling_process="The data in the Adult Income dataset are labeled for the purpose of binary "
                     "classification. Each data point includes various personal and demographic attributes, "
                     "which serve as the features or inputs for the model. The label, which is the target "
                     "variable, indicates whether an individual's annual income is greater than $50,"
                     "000 or less than or equal to $50,000.",
    known_limitation="The Adult Income dataset, like many real-world datasets, has several limitations that "
                     "can affect the performance and fairness of predictive models. One major limitation is "
                     "the presence of errors and noise in the data, such as incorrect or inconsistent "
                     "entries, which can lead to inaccurate predictions. Missing values, often represented by "
                     "a '?', pose another challenge as they require careful handling during data "
                     "preprocessing. Bias is also a significant concern, as the dataset may reflect "
                     "historical inequalities and societal biases, particularly related to race, gender, "
                     "and age, which can lead to unfair model outcomes. Additionally, there are known "
                     "conflicts such as the potential for overfitting to specific demographic patterns "
                     "present in the training data, which might not generalize well to broader, more diverse "
                     "populations. These limitations necessitate robust data cleaning, bias mitigation "
                     "strategies, and continuous monitoring to ensure the model's accuracy and fairness.",
    affected_individuals="Involving affected individuals in the development and deployment of the predictive "
                         "model can enhance transparency and fairness. This can be achieved by engaging with "
                         "customers to explain how their data will be used and the benefits they can expect "
                         "from the predictive services. Obtaining explicit consent from individuals before "
                         "using their data ensures compliance with privacy regulations and respects their "
                         "autonomy. Regularly seeking feedback from customers about the accuracy and fairness "
                         "of the model's predictions allows for adjustments and improvements based on "
                         "real-world experiences. Furthermore, including representatives from diverse "
                         "demographic groups in the model evaluation process can help identify and address "
                         "potential biases, ensuring the model serves all customer segments equitably.",
)
adult_model_card = ModelCard(
    card_name='Adult Income Prediction Model card',
    architecture_size="In the bank use case, we use a logistic regression model from scikit-learn, "
                      "which is relatively simple and interpretable. This model is trained from scratch "
                      "using the Adult Income dataset. Its size is modest, as logistic regression models "
                      "are not memory-intensive and have a straightforward mathematical structure, "
                      "making them suitable for this type of classification task.",
    # hyperparameters=None,
    # training_error=None,
    # validation_error=None,
    # test_error=None,
    # benchmarks_comparison=None,
    limitations_shortcomings="The logistic regression model used in this bank use case has several known "
                             "limitations and shortcomings. It may struggle with generalization if the "
                             "training data is not representative of the broader population, leading to "
                             "biased predictions. The model is also prone to underfitting if the relationship "
                             "between the features and the target variable is complex, as logistic regression "
                             "assumes a linear relationship. Additionally, it may not perform well with "
                             "highly imbalanced data, where one income category significantly outweighs the "
                             "other, potentially resulting in poor predictive performance for the minority "
                             "class. Overfitting can also occur if too many features or interactions are "
                             "included without proper regularization, causing the model to perform well on "
                             "the training data but poorly on new, unseen data.")
