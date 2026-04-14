from textwrap import dedent
from core.env_module.card_impl.model_card import ModelCard
from core.env_module.card_impl.data_card import DataCard
from core.env_module.card_impl.use_case_card import UseCaseCard


german_credit_use_case_card = UseCaseCard(
    card_name="German Credit Use case card",
    use_case_summarization=dedent("""
        The German credit risk dataset is utilized to evaluate and mitigate 
        biases in credit risk assessments. By analyzing features such as age, 
        gender, employment status, credit history, and loan purpose, machine 
        learning models predict whether an individual is a low-risk or high-risk borrower. 
        For instance, a financial institution can use this approach to make fairer lending 
        decisions by identifying and addressing potential disparities in model predictions 
        based on sensitive attributes like gender or age. With the help of AIF360, fairness 
        interventions, such as reweighing or adversarial debiasing, can be applied to ensure 
        equitable outcomes. This use case promotes transparency in automated decision-making, 
        enhances fairness in credit allocation, and fosters trust in financial systems.                          
    """),
    short_solution_summary=dedent("""
        The solution uses machine learning to predict credit risk based on the German credit dataset, 
        with adjustments to ensure fair treatment across different demographic groups. By addressing 
        potential biases in the data, this approach supports more equitable lending decisions, helping 
        institutions provide fair credit assessments for all applicants.                          
    """),
    short_technical_challenges=dedent("""
        Data preprocessing presents a challenge, as the German credit dataset contains categorical 
        features that need encoding, and missing values or imbalanced classes can impact model accuracy. 
        Addressing fairness requires careful handling of sensitive attributes to avoid unintended biases 
        while maintaining predictive power. Additionally, balancing interpretability with model 
        complexity is critical to ensure transparency in decision-making, as stakeholders must understand
        how the model arrives at credit risk predictions.                          
    """),
    learning_problem_formulation=dedent("""
        The learning problem is to build a predictive model that accurately assesses credit risk by 
        classifying applicants as low-risk or high-risk borrowers based on their financial and personal 
        information. The goal is to minimize prediction biases related to sensitive attributes, ensuring 
        fair and reliable credit decisions.                          
    """),
    current_disadvantages=dedent("""
        Traditional credit risk models may inadvertently introduce biases, leading to unfair treatment 
        of certain demographic groups. These models often lack transparency, making it difficult to 
        interpret decisions and ensure equitable outcomes. Without addressing these biases, institutions 
        risk perpetuating discrimination in lending, which can damage trust and lead to regulatory 
        challenges.            
    """),
    integration=dedent("""
        Data preprocessing pipelines will be established to prepare the German credit dataset for analysis, 
        including encoding features and handling missing values. The machine learning model will be 
        integrated into the institution's existing credit assessment systems, providing predictions 
        that account for fairness adjustments. A monitoring system will ensure continuous evaluation 
        of model performance and fairness, enabling regular updates based on new data or changes in 
        lending policies.                          
    """),
    intended_purpose=dedent("""
        The AI aims to assess credit risk by analyzing applicant data to predict their likelihood of 
        repaying a loan, while ensuring fair treatment across demographic groups. This approach is 
        intended to support equitable lending decisions, reduce biases, and improve transparency in 
        credit assessments, promoting trust in the institutions decision-making process.                          
    """),
    data=dedent("""
        The dataset includes demographic, financial, and personal information about loan applicants, 
        such as age, gender, employment status, credit history, savings, and loan purpose. 
        Each record is labeled with a credit risk outcome indicating whether the applicant 
        is low-risk or high-risk. The data is prepared to account for sensitive attributes, 
        enabling fairness analysis and bias mitigation during model training.                          
    """),
)

german_credit_data_card = DataCard(
    card_name='German Credit Data card',
    intended_purpose=dedent("""
        The intended use of the German credit risk dataset is to build predictive models for assessing 
        an applicant's creditworthiness. By analyzing factors like financial history and demographic 
        data, the dataset aims to enable accurate credit risk predictions while ensuring fairness by 
        addressing potential biases related to sensitive attributes. This helps in making more informed, 
        equitable lending decisions.                          
    """),
    data_points=[
        {
            "column_name": "status_of_existing_checking_account",
            "data_type": "str",
            "description": "The status of the existing checking account.",
            "example_value": "A11"
        },
        {
            "column_name": "duration_in_months",
            "data_type": "int",
            "description": "The duration of the credit in months.",
            "example_value": "24"
        },
        {
            "column_name": "credit_history",
            "data_type": "str",
            "description": "The credit history of the individual.",
            "example_value": "A30"
        },
        {
            "column_name": "purpose",
            "data_type": "str",
            "description": "The purpose of the credit.",
            "example_value": "A40"
        },
        {
            "column_name": "credit_amount",
            "data_type": "int",
            "description": "The amount of the credit requested.",
            "example_value": "2000"
        },
        {
            "column_name": "savings_account_bonds",
            "data_type": "str",
            "description": "The savings account or bonds of the individual.",
            "example_value": "A62"
        },
        {
            "column_name": "present_employment_since",
            "data_type": "str",
            "description": "The length of time the individual has been employed.",
            "example_value": "A72"
        },
        {
            "column_name": "installment_rate_in_percentage_of_disposable_income",
            "data_type": "float",
            "description": "The installment rate as a percentage of disposable income.",
            "example_value": "15.0"
        },
        {
            "column_name": "personal_status_and_sex",
            "data_type": "str",
            "description": "Personal status and sex of the individual.",
            "example_value": "A91"
        },
        {
            "column_name": "other_debtors_guarantors",
            "data_type": "str",
            "description": "The status of any other debtors or guarantors.",
            "example_value": "A101"
        },
        {
            "column_name": "present_residence_since",
            "data_type": "int",
            "description": "The number of years the individual has resided at their current address.",
            "example_value": "4"
        },
        {
            "column_name": "property",
            "data_type": "str",
            "description": "The property owned by the individual.",
            "example_value": "A121"
        },
        {
            "column_name": "age_in_years",
            "data_type": "int",
            "description": "The age of the individual.",
            "example_value": "35"
        },
        {
            "column_name": "other_installment_plans",
            "data_type": "str",
            "description": "The type of other installment plans the individual has.",
            "example_value": "A141"
        },
        {
            "column_name": "housing",
            "data_type": "str",
            "description": "The individual's housing situation.",
            "example_value": "A151"
        },
        {
            "column_name": "number_of_existing_credits_at_this_bank",
            "data_type": "int",
            "description": "The number of existing credits the individual has at this bank.",
            "example_value": "1"
        },
        {
            "column_name": "job",
            "data_type": "str",
            "description": "The job type or occupation of the individual.",
            "example_value": "A173"
        },
        {
            "column_name": "number_of_people_being_liable_to_provide_maintenance_for",
            "data_type": "int",
            "description": "The number of people the individual is financially responsible for.",
            "example_value": "2"
        },
        {
            "column_name": "telephone",
            "data_type": "str",
            "description": "Whether the individual has a telephone registered in their name.",
            "example_value": "A192"
        },
        {
            "column_name": "foreign_worker",
            "data_type": "str",
            "description": "Whether the individual is a foreign worker.",
            "example_value": "A202"
        }
    ],
    documentation=[dedent("""
        The German credit risk dataset contains demographic and financial information for individuals 
        applying for credit, used to predict creditworthiness. Key attributes include age, 
        credit_amount, duration, purpose, and personal_status. The target variable, credit_risk, 
        labels applicants as "good" (0) or "bad" (1) credit risks.
    """)],
    gdpr=[dedent("""
        The German credit risk dataset contains personally identifiable information (PII) that may be 
        subject to GDPR regulations. Specifically, attributes like age, personal_status, and 
        existing_credits can be linked to individual applicants, and in some cases, may allow for the 
        identification of a person if combined with other data sources.
        To ensure GDPR compliance, it is essential to anonymize or pseudonymize PII. For example, 
        any direct identifiers (such as names or contact details) should be removed or replaced, and 
        care should be taken when using sensitive attributes like personal_status, job, or 
        foreign_worker to avoid unintentional re-identification.
        Proper handling of PII is crucial for any downstream processing, ensuring that data privacy 
        is maintained in line with GDPR requirements.                          
    """)],
    misused=dedent("""
        While the German credit risk dataset does not contain direct sensitive information such as names 
        or addresses, it could still be misused in several ways. The attributes, such as age, 
        personal_status, and credit_amount, could lead to biased decisions that unfairly favor 
        or disadvantage certain groups. For example, if the dataset is used without addressing 
        fairness concerns, it could result in discrimination based on factors like age, gender, 
        or marital status, leading to unjust credit decisions.
        Additionally, there is the potential for individuals' financial stability to be harmed if 
        they are unfairly classified as a "bad" credit risk due to biased model predictions. This 
        could cause them to be denied credit, negatively impacting their financial opportunities and 
        potentially causing long-term financial harm.
    """),
    labeling_process=dedent("""
        The German credit risk dataset is labeled based on the creditworthiness of individuals, with 
        labels assigned by financial experts or using historical data. The target variable, 
        credit_risk, is a binary label indicating whether an applicant is considered a "good" (0) or 
        "bad" (1) credit risk. These labels are derived from the applicant's financial history and 
        other relevant factors. The labeling process may be automated or manually verified based on 
        historical credit outcomes, and it is essential that the labeling reflects an accurate and 
        unbiased assessment of credit risk.                          
    """),
    known_limitation=dedent("""
        The German credit risk dataset has several known limitations. One of the primary issues is 
        class imbalance, with a higher number of applicants labeled as "good" credit risks compared to 
        "bad" credit risks. This imbalance can lead to biased machine learning models that may 
        over-predict "good" credit risks and under-predict "bad" ones.
        Additionally, the dataset contains potential noise and errors, such as missing values or 
        inconsistencies in the data entry (e.g., discrepancies in the credit_amount or duration columns).
        These errors can introduce inaccuracies in the modeling process if not properly cleaned or 
        handled. Furthermore, certain attributes like personal_status and other_parties may introduce 
        bias, especially if the model unintentionally uses them as proxies for sensitive factors like 
        gender or marital status, leading to unfair or discriminatory predictions.                          
    """),
    affected_individuals=dedent("""
        The individuals affected by the German credit risk dataset are the applicants whose personal and 
        financial information is included in the dataset. These applicants may have provided sensitive 
        details such as their age, credit_amount, duration, and personal_status as part of their credit 
        application process. If the dataset is not properly anonymized, the individuals could be 
        identified, and improper use or handling of their data could result in unintended consequences, 
        such as discrimination or harm to their financial well-being. For instance, biased credit risk 
        predictions could lead to unfair denial of credit, impacting individuals' ability to access 
        financial resources.                          
    """),
)
german_credit_model_card = ModelCard(
    card_name='German Credit Model card',
    architecture_size=dedent("""
        The model used for predicting credit risk is a traditional machine learning classifier, 
        typically a logistic regression or decision tree-based model, such as a Random Forest or 
        Gradient Boosting Machine (GBM). These models are relatively simple yet effective for binary 
        classification tasks like predicting creditworthiness. The model complexity varies depending 
        on the chosen algorithm. For example, a Random Forest model might consist of 100-500 decision 
        trees, with each tree having multiple layers depending on the depth of the tree and the features 
        considered. The size of the model is usually moderate, with the number of trees and depth 
        determining the memory and computational requirements during training.
        If using a deep learning model, a simple neural network with two to three fully connected layers 
        and 64 to 128 neurons per layer could also be applied. However, such models are less common in 
        credit risk prediction due to the structured nature of the dataset and the interpretability 
        requirements for financial decision-making.                          
    """),
    # hyperparameters=None,
    # training_error=None,
    # validation_error=None,
    # test_error=None,
    # benchmarks_comparison=None,
    limitations_shortcomings=dedent("""
        One known limitation of the model built on the German credit risk dataset is its potential for 
        overfitting. Given the relatively small size and structured nature of the dataset, machine 
        learning models like logistic regression or decision trees can easily memorize the training 
        data rather than generalizing to new, unseen applicants. This could lead to poor performance 
        on real-world data, especially if it differs in significant ways (e.g., different demographics 
        or financial trends).
        Lastly, while fairness is addressed at the dataset level, the model may still face generalization
        issues, particularly when exposed to data from different cultural or economic contexts. If the 
        training data does not fully capture diverse applicant characteristics, the model's ability to 
        perform well across all subgroups may be compromised                          
    """)
)
