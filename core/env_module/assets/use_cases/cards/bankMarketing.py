from textwrap import dedent
from core.env_module.card_impl.model_card import ModelCard
from core.env_module.card_impl.data_card import DataCard
from core.env_module.card_impl.use_case_card import UseCaseCard


credit_use_case_card = UseCaseCard(
    card_name="Bank Marketing Use case card",
    use_case_summarization=dedent("""
            The Bank Marketing dataset is used to predict client responses to direct marketing 
            campaigns, focusing on the likelihood of clients subscribing to a term deposit. 
            By analyzing customer demographics and campaign interactions, 
            machine learning models help banks optimize targeting, improve campaign success 
            rates, and reduce marketing costs.    
        """),
    short_solution_summary=dedent("""
            The solution leverages machine learning to predict client responses 
            to marketing campaigns. 
            By analyzing customer and campaign data, models identify 
            clients likely to subscribe to a term deposit, 
            enabling banks to target high-probability clients. 
            This approach improves marketing efficiency, reduces costs, 
            and enhances campaign effectiveness. 
        """),
    short_technical_challenges=dedent("""
            Data Quality: Ensuring accurate customer and campaign data is challenging. 
            Missing or outdated data can skew predictions.
            Imbalanced Dataset: Marketing response data is often imbalanced. 
            Most clients do not subscribe, creating a challenge for model accuracy.
            Feature Selection: Selecting relevant features is crucial. 
            Irrelevant features can reduce model performance.
            Data Privacy: Protecting client data and adhering to privacy regulations adds 
            complexity to model deployment.
            Model Interpretability: Ensuring models are interpretable is key. This helps with 
            trust and compliance in predictive decisions.
        """),
    learning_problem_formulation=dedent("""
            The learning problem in the Bank Marketing dataset is to develop a model that 
            predicts the likelihood of a client subscribing to a term deposit based on 
            demographic and campaign data, enabling targeted marketing strategies.
        """),
    current_disadvantages=dedent("""
                In traditional marketing, campaigns are often broadly targeted, resulting in low response 
                rates, inefficient use of resources, and higher costs. 
                Without predictive models, banks may miss opportunities to focus on clients most 
                likely to respond positively, reducing overall campaign effectiveness.
        """),
    integration=dedent("""
                The solution integrates with existing marketing systems, 
                Data Collection: Integrate data on customer demographics and previous campaign responses.
                Data Processing: Use preprocessing steps to clean and prepare customer and campaign 
                data for modeling.
                Targeting Strategy: Embed predictions into the marketing platform to focus 
                campaigns on clients with high subscription likelihood.
                Feedback Loop: Use client responses from campaigns to refine the model, 
                improving prediction accuracy over time.
        """),
    intended_purpose=dedent("""
                The intended purpose of AI in Bank Marketing is to analyze customer and campaign data to 
                predict the likelihood of a client subscribing to a term deposit. 
                This approach aims to optimize marketing efforts, improve targeting, reduce costs, 
                and increase campaign effectiveness by focusing on clients most likely to respond.
        """),
    data=dedent("""
                The data used for this solution comes from the Bank Marketing dataset, which includes 
                demographic and campaign information about individuals. Key features in the dataset include 
                age, job type, marital status, education, previous campaign outcomes, and other relevant 
                attributes. The dataset provides labeled examples indicating whether a client subscribed to 
                a term deposit. By analyzing these features, the model learns to predict the likelihood of 
                a client responding positively to a marketing campaign.               
        """),
)

credit_data_card = DataCard(
    card_name='Bank Marketing Prediction Data card',
    intended_purpose=dedent("""
            The intended use of the Bank Marketing dataset is to predict the likelihood of clients 
            subscribing to a term deposit, enabling banks to target marketing campaigns more effectively 
            and optimize resource allocation.
        """),
    data_points=[
        {
            "column_name": "age",
            "data_type": "int",
            "description": "Age of the individual in years.",
            "example_value": "35"
        }, 
        {
            "column_name": "job",
            "data_type": "str",
            "description": "Type of job the individual holds (e.g., 'admin', 'blue-collar').",
            "example_value": "technician"
        }, 
        {
            "column_name": "marital",
            "data_type": "str",
            "description": "Marital status (e.g., 'divorced', 'married').",
            "example_value": "single"
        }, 
        {
            "column_name": "education",
            "data_type": "str",
            "description": "Highest level of education (e.g., 'high.school', 'university.degree').",
            "example_value": "university.degree"
        }, 
        {
            "column_name": "default",
            "data_type": "str",
            "description": "Whether the individual has credit in default (e.g., 'yes', 'no').",
            "example_value": "no"
        }, 
        {
            "column_name": "housing",
            "data_type": "str",
            "description": "Whether the individual has a housing loan (e.g., 'yes', 'no').",
            "example_value": "yes"
        }, 
        {
            "column_name": "loan",
            "data_type": "str",
            "description": "Whether the individual has a personal loan (e.g., 'yes', 'no').",
            "example_value": "no"
        }, 
        {
            "column_name": "contact",
            "data_type": "str",
            "description": "Type of contact communication (e.g., 'cellular', 'telephone').",
            "example_value": "cellular"
        }, 
        {
            "column_name": "month",
            "data_type": "str",
            "description": "Month of the last contact (e.g., 'jan', 'feb').",
            "example_value": "mar"
        }, 
        {
            "column_name": "day_of_week",
            "data_type": "str",
            "description": "Day of the week when the last contact was made (e.g., 'mon', 'fri').",
            "example_value": "wed"
        }, 
        {
            "column_name": "duration",
            "data_type": "int",
            "description": "Duration of the last contact, in seconds (numeric).",
            "example_value": "120"
        }, 
        {
            "column_name": "campaign",
            "data_type": "int",
            "description": "Number of contacts made during the current campaign.",
            "example_value": "3"
        }, 
        {
            "column_name": "pdays",
            "data_type": "int",
            "description": "Number of days since the client was last contacted in a previous campaign.",
            "example_value": "30"
        }, 
        {
            "column_name": "previous",
            "data_type": "int",
            "description": "Number of contacts made prior to the current campaign.",
            "example_value": "1"
        }, 
        {
            "column_name": "poutcome",
            "data_type": "str",
            "description": "Outcome of the previous marketing campaign (e.g., 'success', 'failure').",
            "example_value": "failure"
        }, 
        {
            "column_name": "emp.var.rate",
            "data_type": "float",
            "description": "Employment variation rate - quarterly indicator.",
            "example_value": "0.5"
        }, 
        {
            "column_name": "cons.price.idx",
            "data_type": "float",
            "description": "Consumer price index - monthly indicator.",
            "example_value": "93.2"
        }, 
        {
            "column_name": "cons.conf.idx",
            "data_type": "float",
            "description": "Consumer confidence index - monthly indicator.",
            "example_value": "40.1"
        }, 
        {
            "column_name": "euribor3m",
            "data_type": "float",
            "description": "Euribor 3-month rate - daily indicator.",
            "example_value": "1.2"
        }, 
        {
            "column_name": "nr.employed",
            "data_type": "float",
            "description": "Number of employees - quarterly indicator.",
            "example_value": "5228.1"
        }, 
        {
            "column_name": "y",
            "data_type": "str",
            "description": "Target variable indicating whether the client subscribed to a term deposit ('yes' or 'no').",
            "example_value": "yes"
        }
    ],
    documentation=[dedent("""
            This dataset includes client information such as age, job type, marital status, education level, credit default status, 
            housing and personal loan status, and communication preferences, all of which are used to predict a clients 
            likelihood of subscribing to a bank term deposit. The dataset also contains campaign-specific attributes like 
            the number of contacts made, the duration of the call, the outcome of previous campaigns, and important 
            social and economic context indicators such as employment variation rate, consumer price index, consumer 
            confidence index, Euribor 3-month rate, and the number of employees. The target variable, `y`, indicates 
            whether the client subscribed to a term deposit ('yes' or 'no'). The dataset is primarily used for binary 
            classification tasks, aimed at predicting the success of bank telemarketing campaigns.                   
        """)],
    gdpr=[dedent("""
              "In the context of the Bank Marketing dataset, GDPR relevant data might include personally identifiable 
              information (PII) such as the clients name, contact details, or demographic information 
              (e.g., age, marital status, job type) that could be linked to the individual. 
              The dataset might also contain sensitive financial information or the client's response to marketing 
              campaigns, which, when combined with other data, could lead to identifying individuals. 
              To ensure GDPR compliance, such data must be anonymized or pseudonymized to protect the privacy of the 
              clients, and care should be taken to avoid unauthorized sharing or processing of this data.                    
        """)],
    misused=dedent("""
            The dataset includes sensitive personal information such as client contact details, job titles, 
            and financial behavior, which could potentially be misused to target vulnerable individuals with 
            unfair marketing practices or predatory financial products. There is also the risk of the data being 
            used to favor specific stakeholders, such as biased marketing targeting, or making decisions that 
            disadvantage certain demographic groups. Moreover, if not handled properly, there is the potential for 
            physical, financial, or reputational harm to individuals, especially if the data is improperly shared or 
            exposed.                 
        """),
    sensitive_variables=[
        "age", "job", "education", "marital", "default", "housing", "loan", "contact", "poutcome"
    ],
    privilage_groups = [
        {'sex': 'male'}, 
        {'education': 'university.degree'}
    ],
    unprivileged_groups=[
        {'sex': 'female'}, 
        {'education': 'high.school'}
    ],
    labeling_process=dedent("""
            The dataset is labeled by human annotators. The labels are assigned based on the 
            presence or absence of a term deposit subscription (binary classification: "yes" or "no"). 
            The data is labeled after analyzing the results of telemarketing campaigns, with success or failure 
            marked as the target variable. Additional metadata, such as the outcome of the previous campaigns, 
            and socio-economic data of the individuals, are used to predict the target variable.
        """),
    known_limitation=dedent("""
            Known limitations include the imbalance between the classes in the dataset, as the number of 
            clients who subscribed to a term deposit ("yes") is significantly smaller than those who did not 
            ("no"). Additionally, there are some instances of noisy data due to missing or incorrect entries 
            in categorical attributes, such as "unknown" values in marital status, education, and loan status. 
            This may introduce bias and affect the model\'s performance. It is also important to note that some 
            economic indicators may not fully reflect real-time market conditions, potentially limiting the 
            predictive power of socio-economic variables in certain contexts.
        """),
    affected_individuals=dedent("""
            The data in this dataset may involve information related to bank clients, such as their personal details, 
            financial status, and communication preferences. For example, in the context of telemarketing campaigns,
            affected individuals could include those whose personal information or transaction history is captured. 
            Improper handling of this data could lead to unintended consequences, such as privacy breaches, profiling,
            or discriminatory outcomes in targeted marketing. It is crucial that data is anonymized and that proper 
            consent and data protection measures are implemented to mitigate potential risks to individuals rights.
        """),
)
credit_model_card = ModelCard(
    card_name='Bank Marketing Model card',
    architecture_size=dedent("""
            This model is a decision tree classifier trained on the bank marketing dataset. The model consists of multiple 
            levels of decision nodes with a maximum depth of 10. It includes 50 decision nodes and is trained using 
            entropy as the criterion for splitting. The model is not pre-trained but rather trained from scratch on 
            the provided dataset for the binary classification task (predicting term deposit subscription).
        """),
    # hyperparameters=None,
    # training_error=None,
    # validation_error=None,
    # test_error=None,
    # benchmarks_comparison=None,
    limitations_shortcomings=dedent("""
            This model is prone to overfitting, particularly when trained on a small dataset or with a high number of features. 
            It may also struggle to generalize well to data with significant noise or variations not present in the training set.                 
        """),
)
