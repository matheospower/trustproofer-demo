from textwrap import dedent
from core.env_module.card_impl.model_card import ModelCard
from core.env_module.card_impl.data_card import DataCard
from core.env_module.card_impl.use_case_card import UseCaseCard


compas_use_case_card = UseCaseCard(
    card_name="COMPAS Use case card",
    use_case_summarization=dedent("""
        Recidivism risk prediction uses machine learning to evaluate the likelihood that a criminal 
        defendant will re-offend after being released. The COMPAS dataset contains features like age, 
        sex, race, prior criminal history, and risk scores that are used to predict whether an individual
        will commit another crime. By analyzing this data, predictive models aim to assist in judicial 
        decision-making, such as determining bail, parole, or sentencing. The goal is to create fair and
        accurate risk assessments that help reduce recidivism and ensure appropriate sentencing, while 
        mitigating potential biases based on demographic factors like race and gender. These predictions
        are important in criminal justice systems for managing resources effectively and promoting public
        safety.                          
    """),
    short_solution_summary=dedent("""
        "Recidivism risk prediction uses machine learning to assess the likelihood that individuals will 
        re-offend, allowing for more informed decisions in the criminal justice system. By analyzing 
        factors like age, criminal history, and prior offenses, predictive models can provide risk 
        scores to assist in parole, bail, or sentencing decisions. This solution aims to improve 
        decision-making accuracy, ensure public safety, and reduce recidivism. By utilizing historical 
        data to predict future behavior, it helps ensure that individuals are appropriately managed 
        within the justice system, promoting fairness and reducing costs associated with incarceration 
        and re-offending.                         
    """),
    short_technical_challenges=dedent("""
        Data Collection and Quality: The accuracy of data used to predict recidivism risk can be impacted
        by incomplete or inconsistent records, such as missing demographic information or criminal 
        history details.
        "Model Training: Creating predictive models that accurately assess recidivism risk can be 
        challenging due to the complexity of the data and potential biases in the features, such as 
        race and gender. Balancing the dataset to ensure fair predictions while maintaining model 
        performance is a key issue.
        "Fairness and Bias: Ensuring that the predictive model does not perpetuate or amplify existing 
        biases within the justice system, particularly when it comes to sensitive attributes like race 
        or gender. This challenge requires careful handling of training data and model evaluation to 
        avoid unfair outcomes                          
    """),
    learning_problem_formulation=dedent("""
        The learning problem in recidivism risk prediction is to develop machine learning models that 
        can accurately assess the likelihood of an individual re-offending based on historical data 
        such as age, prior criminal history, and demographic information. The goal is to predict future 
        criminal behavior to inform decisions related to parole, sentencing, and rehabilitation, 
        ensuring fairness and accuracy in these critical judicial processes.                          
    """),
    current_disadvantages=dedent("""
        Current risk assessment methods in the criminal justice system, such as manual evaluations and 
        traditional sentencing guidelines, can be inconsistent, biased, and overly reliant on subjective
        judgments. These methods often lead to unfair outcomes, particularly for marginalized groups, 
        with disparities in sentencing and parole decisions based on race, gender, or socioeconomic 
        status. The lack of data-driven approaches can also result in inefficient resource allocation, 
        with some individuals receiving unnecessarily harsh sentences, while others may be released 
        without adequate risk management.                          
    """),
    integration=dedent("""
        Data Collection: Gather historical and real-time data on criminal defendants, including 
        demographic information, criminal history, and previous risk scores, from existing justice 
        system databases.
        Data Preprocessing: Clean and standardize the collected data to handle missing values, 
        inconsistencies, and ensure that it is ready for analysis.
        Risk Assessment: Integrate predictive risk models into the judicial decision-making process to 
        assist with sentencing, parole, and bail decisions. These models will provide real-time 
        recidivism risk scores based on the defendant's data.
        Feedback Loop: Continuously collect outcomes (such as re-offending rates) to evaluate and 
        refine the predictive models, ensuring that they improve over time and adapt to changing 
        patterns in criminal behavior.                          
    """),
    intended_purpose=dedent("""
        The intended purpose of AI in recidivism risk prediction is to analyze data from criminal justice 
        records to assess the likelihood that an individual will re-offend. By providing objective risk 
        scores, AI aims to assist in making fairer and more consistent decisions regarding bail, 
        sentencing, and parole. This approach seeks to reduce human biases in the decision-making 
        process, improve resource allocation, and enhance the overall effectiveness and fairness of 
        the criminal justice system.                          
    """),
    data=dedent("""
        Demographic Data: Information such as age, sex, race, and socioeconomic status of individuals 
        within the criminal justice system.
        Criminal History Records: Data detailing prior offenses, charges, convictions, and past 
        sentencing or parole decisions.
        Risk Assessment Scores: Historical risk scores assigned to individuals based on previous 
        assessments, indicating the likelihood of recidivism.
        Outcome Data: Information on whether individuals re-offended after release, including details 
        of any subsequent arrests, convictions, or incarcerations.                   
    """),
)

compas_data_card = DataCard(
    card_name='COMPAS Data card',
    intended_purpose=dedent("""
        The intended use of the COMPAS dataset is to develop models that predict the likelihood of an 
        individual re-offending, based on their demographic and criminal history data. 
        These predictions are intended to assist in making informed decisions regarding bail, 
        sentencing, and parole, aiming to improve fairness and consistency in the criminal justice 
        system. By analyzing patterns in past data, the dataset helps identify risk factors for 
        recidivism and provides decision-makers with objective risk assessments to guide their actions.                          
    """),
    data_points=[
                {
            "column_name": "id",
            "data_type": "int",
            "description": "Unique identifier for each individual in the dataset.",
            "example_value": "1"
        }, {
            "column_name": "name",
            "data_type": "str",
            "description": "Full name of the individual.",
            "example_value": "Miguel Hernandez"
        }, {
            "column_name": "first",
            "data_type": "str",
            "description": "First name of the individual.",
            "example_value": "Miguel"
        }, {
            "column_name": "last",
            "data_type": "str",
            "description": "Last name of the individual.",
            "example_value": "Hernandez"
        }, {
            "column_name": "compas_screening_date",
            "data_type": "str",
            "description": "Date when the COMPAS screening was performed.",
            "example_value": "2013-08-14"
        }, {
            "column_name": "sex",
            "data_type": "str",
            "description": "Gender of the individual (Male/Female).",
            "example_value": "Male"
        }, {
            "column_name": "dob",
            "data_type": "str",
            "description": "Date of birth of the individual.",
            "example_value": "1947-04-18"
        }, {
            "column_name": "age",
            "data_type": "int",
            "description": "Age of the individual at the time of the screening.",
            "example_value": "69"
        }, {
            "column_name": "age_cat",
            "data_type": "str",
            "description": "Age category of the individual.",
            "example_value": "Greater than 45"
        }, {
            "column_name": "race",
            "data_type": "str",
            "description": "Race of the individual.",
            "example_value": "Other"
        }, {
            "column_name": "juv_fel_count",
            "data_type": "int",
            "description": "Number of juvenile felony charges the individual has.",
            "example_value": "0"
        }, {
            "column_name": "decile_score",
            "data_type": "int",
            "description": "Risk assessment score based on the individual's likelihood to re-offend.",
            "example_value": "1"
        }, {
            "column_name": "juv_misd_count",
            "data_type": "int",
            "description": "Number of juvenile misdemeanor charges the individual has.",
            "example_value": "0"
        }, {
            "column_name": "juv_other_count",
            "data_type": "int",
            "description": "Number of other juvenile charges the individual has.",
            "example_value": "0"
        }, {
            "column_name": "priors_count",
            "data_type": "int",
            "description": "Number of prior convictions the individual has.",
            "example_value": "0"
        }, {
            "column_name": "days_b_screening_arrest",
            "data_type": "int",
            "description": "Number of days between the COMPAS screening and the individual's most recent arrest.",
            "example_value": "-1"
        }, {
            "column_name": "c_jail_in",
            "data_type": "str",
            "description": "Timestamp for when the individual entered jail.",
            "example_value": "2013-08-13 06:03:42"
        }, {
            "column_name": "c_jail_out",
            "data_type": "str",
            "description": "Timestamp for when the individual was released from jail.",
            "example_value": "2013-08-14 05:41:20"
        }, {
            "column_name": "c_case_number",
            "data_type": "str",
            "description": "Unique case number for the individual's charge.",
            "example_value": "13011352CF10A"
        }, {
            "column_name": "c_offense_date",
            "data_type": "str",
            "description": "Date the offense was committed.",
            "example_value": "2013-08-13"
        }, {
            "column_name": "c_arrest_date",
            "data_type": "str",
            "description": "Date the individual was arrested.",
            "example_value": "2013-08-13"
        }, {
            "column_name": "c_days_from_compas",
            "data_type": "int",
            "description": "Number of days between the COMPAS screening and the individual's most recent arrest.",
            "example_value": "0"
        }, {
            "column_name": "c_charge_degree",
            "data_type": "str",
            "description": "Severity of the charge (e.g., 'F' for felony, 'M' for misdemeanor).",
            "example_value": "F"
        }, {
            "column_name": "c_charge_desc",
            "data_type": "str",
            "description": "Description of the charge (e.g., 'Aggravated Assault w/Firearm').",
            "example_value": "Aggravated Assault w/Firearm"
        }, {
            "column_name": "is_recid",
            "data_type": "int",
            "description": "Indicates whether the individual re-offended (1 for re-offended, 0 for did not re-offend).",
            "example_value": "0"
        }, {
            "column_name": "r_case_number",
            "data_type": "str",
            "description": "Unique case number for the individual's recidivism event.",
            "example_value": "13011352CF10A"
        }, {
            "column_name": "r_charge_degree",
            "data_type": "str",
            "description": "Severity of the charge for recidivism event.",
            "example_value": "F"
        }, {
            "column_name": "r_days_from_arrest",
            "data_type": "int",
            "description": "Number of days between the individual's arrest and recidivism event.",
            "example_value": "0"
        }, {
            "column_name": "r_offense_date",
            "data_type": "str",
            "description": "Date of the recidivism offense.",
            "example_value": "2014-07-07"
        }, {
            "column_name": "r_charge_desc",
            "data_type": "str",
            "description": "Description of the recidivism offense charge.",
            "example_value": "Aggravated Assault w/Firearm"
        }, {
            "column_name": "violent_recid",
            "data_type": "int",
            "description": "Indicates if the recidivism event was violent (1 for violent, 0 for non-violent).",
            "example_value": "0"
        }, {
            "column_name": "is_violent_recid",
            "data_type": "int",
            "description": "Indicates if the recidivism event involved violence (1 for violent, 0 for non-violent).",
            "example_value": "0"
        }, {
            "column_name": "vr_case_number",
            "data_type": "str",
            "description": "Unique case number for the violent recidivism event.",
            "example_value": "13011352CF10A"
        }, {
            "column_name": "vr_charge_degree",
            "data_type": "str",
            "description": "Severity of the violent recidivism charge.",
            "example_value": "F"
        }, {
            "column_name": "vr_offense_date",
            "data_type": "str",
            "description": "Date of the violent recidivism offense.",
            "example_value": "2014-07-07"
        }, {
            "column_name": "vr_charge_desc",
            "data_type": "str",
            "description": "Description of the violent recidivism offense.",
            "example_value": "Aggravated Assault w/Firearm"
        }, {
            "column_name": "type_of_assessment",
            "data_type": "str",
            "description": "Type of risk assessment conducted (e.g., 'Risk of Recidivism').",
            "example_value": "Risk of Recidivism"
        }, {
            "column_name": "decile_score",
            "data_type": "int",
            "description": "Risk decile score assigned to the individual based on recidivism likelihood.",
            "example_value": "1"
        }, {
            "column_name": "score_text",
            "data_type": "str",
            "description": "Categorical description of the risk score (e.g., 'Low', 'Medium', 'High').",
            "example_value": "Low"
        }, {
            "column_name": "screening_date",
            "data_type": "str",
            "description": "Date when the risk screening was conducted.",
            "example_value": "2013-08-14"
        }, {
            "column_name": "v_type_of_assessment",
            "data_type": "str",
            "description": "Type of risk assessment for violent recidivism.",
            "example_value": "Risk of Violence"
        }, {
            "column_name": "v_decile_score",
            "data_type": "int",
            "description": "Violent recidivism decile score.",
            "example_value": "1"
        }, {
            "column_name": "v_score_text",
            "data_type": "str",
            "description": "Categorical description of the violent recidivism risk score.",
            "example_value": "Low"
        }, {
            "column_name": "v_screening_date",
            "data_type": "str",
            "description": "Date of the violent recidivism risk screening.",
            "example_value": "2013-08-14"
        }, {
            "column_name": "in_custody",
            "data_type": "int",
            "description": "Indicates if the individual is currently in custody (1 for in custody, 0 for out of custody).",
            "example_value": "0"
        }, {
            "column_name": "out_custody",
            "data_type": "int",
            "description": "Indicates if the individual is out of custody (1 for out of custody, 0 for in custody).",
            "example_value": "1"
        }, {
            "column_name": "priors_count",
            "data_type": "int",
            "description": "Count of prior convictions for the individual.",
            "example_value": "0"
        }, {
            "column_name": "start",
            "data_type": "str",
            "description": "Start date for the recidivism tracking period.",
            "example_value": "2014-07-07"
        }, {
            "column_name": "end",
            "data_type": "str",
            "description": "End date for the recidivism tracking period.",
            "example_value": "2014-07-14"
        }, {
            "column_name": "event",
            "data_type": "int",
            "description": "Event type indicator (e.g., 0 for no recidivism, 1 for recidivism).",
            "example_value": "0"
        }, {
            "column_name": "two_year_recid",
            "data_type": "int",
            "description": "Indicates whether the individual re-offended within two years (1 for re-offended, 0 for did not re-offend).",
            "example_value": "0"
        }

    ],
    documentation=[dedent("""
       This dataset contains detailed records from the COMPAS risk assessment tool, which assesses the 
       likelihood of an individual re-offending. The dataset includes demographic information such as 
       the individual's sex, age, and race, along with a history of juvenile charges, prior convictions,
       and risk scores. It also includes timestamps related to the individual's interactions with the 
       criminal justice system, such as arrest and jail dates. The primary label in the dataset, 
       two_year_recid, indicates whether the individual was arrested for a new offense within two 
       years of the COMPAS assessment. This dataset also includes risk scores (decile_score), which 
       categorize individuals based on their likelihood of recidivism, and associated labels 
       (score_text) that classify the risk as 'Low', 'Medium', or 'High'. The data allows for analysis 
       of recidivism trends, bias in risk scoring, and provides a foundation for fairness audits and 
       the development of predictive models. The dataset includes important metadata for contextualizing
       the attributes and labels, such as mappings for sex, race, and recidivism outcomes. Users can 
       leverage this dataset to explore potential biases in the criminal justice system and develop 
       tools for improving predictive accuracy while considering fairness.                   
    """)],
    gdpr=[dedent("""
        In the context of the COMPAS dataset, GDPR-relevant data includes personally identifiable 
        information (PII) such as the names, dates of birth, and potentially other demographic 
        details like race and sex. These attributes, which can be linked to individuals, would be 
        considered PII under GDPR. Additionally, the dataset includes data about individuals' prior 
        criminal records, recidivism risk assessments, and incarceration history, all of which could be 
        linked to specific persons. To ensure GDPR compliance, it is important to anonymize or 
        pseudonymize such data, removing or encoding any direct identifiers. This protects the 
        privacy of the individuals involved while still allowing for the analysis of criminal 
        justice trends and risk assessment models. Moreover, care must be taken when handling sensitive 
        data to ensure it is processed in a secure and transparent manner, as required by GDPR 
        regulations.                          
    """)],
    misused=dedent("""
        The COMPAS dataset, while containing sensitive information related to individuals criminal justice 
        history, has the potential to be misused in several ways. For instance, the data could be used 
        to unfairly favor one of the stakeholders involved, such as law enforcement or judicial 
        decision-makers, potentially reinforcing existing biases or disparities. If predictive models 
        based on this data are not carefully managed, they could lead to biased decision-making that 
        unfairly targets specific demographic groups, such as minorities or those with prior criminal 
        records. Additionally, the dataset, when misused, could harm individuals both physically and 
        financially. For example, inaccurate risk assessments could lead to longer sentences, wrongful 
        arrests, or unfair treatment based on predictions of recidivism. There is also the risk that 
        individuals may be stigmatized or discriminated against based on their scores or personal 
        information, leading to long-term social and economic consequences. Therefore, it is crucial 
        to handle the data responsibly, ensuring fairness and transparency in its usage to avoid such 
        harms.                          
    """),
    labeling_process=dedent("""
        The COMPAS dataset is labeled based on the outcome of an individuals recidivism risk assessment. 
        The primary label used is two_year_recid, which indicates whether the individual re-offended 
        within two years of the COMPAS assessment. This label is typically binary, with 1 representing 
        that the individual re-offended (i.e., recidivism occurred) and 0 indicating no re-offense 
        within the specified time frame. Additionally, other labels related to risk levels, such as 
        decile_score and score_text, are used to categorize individuals based on their likelihood of 
        re-offending, where the score_text might describe the risk as 'Low', 'Medium', or 'High'. 
        These labels are determined by the COMPAS risk assessment algorithm and provide the basis for 
        evaluating recidivism prediction models. The datasets labeling process is not done through
        human annotators but rather through the algorithm's automated assessment of recidivism risk.                          
    """),
    known_limitation=dedent("""
        The COMPAS dataset has several known limitations and shortcomings that can impact its utility and 
        fairness. One significant limitation is the imbalance in the data, particularly in the 
        distribution of recidivism outcomes, which can affect the performance of machine learning 
        models and lead to biased predictions. Additionally, the dataset contains potential biases 
        in the form of overrepresentation of certain demographic groups, such as racial minorities, 
        which may result in skewed recidivism risk scores. There are also concerns regarding errors 
        due to noisy data, especially in variables like prior convictions or charge details, which 
        may contain inconsistencies or inaccuracies. Another key limitation is the reliance on the 
        COMPAS risk assessment algorithm itself, which has been criticized for introducing racial and 
        socio-economic biases into the predictions. These limitations and biases must be carefully 
        considered when using the dataset for any analysis or model training to avoid perpetuating 
        discrimination or unfair treatment in predictive justice systems.                          
    """),
    affected_individuals=dedent("""
        The COMPAS dataset involves personal information and actions of individuals within the criminal 
        justice system. Specifically, it includes sensitive data such as individuals' sex, age, race, 
        prior criminal records, and details about their interactions with law enforcement, such as 
        arrest dates and charge descriptions. The affected individuals in this dataset are those who 
        have undergone risk assessments related to recidivism, and their data is used to predict the 
        likelihood of re-offending. Misuse or improper handling of this data could have serious 
        consequences for these individuals, including wrongful classification of recidivism risk, 
        potential harm to their reputations, or discriminatory treatment. For instance, individuals 
        may be unfairly stigmatized based on their predicted risk scores, leading to adverse outcomes 
        in their legal proceedings or future assessments. It is crucial to ensure the ethical use and 
        protection of such data to prevent harm to the affected individuals.                          
    """),
)
compas_model_card = ModelCard(
    card_name='COMPAS Model card',
    architecture_size=dedent("""
        The model used for predicting recidivism risk based on the COMPAS dataset can vary in complexity 
        depending on the specific implementation. A typical approach involves machine learning models 
        such as logistic regression, decision trees, or random forests, which are relatively simple 
        but effective for classification tasks. These models typically take input features such as sex, 
        age, race, prior offenses, and charge details, and output a predicted recidivism risk score or 
        label. For more complex approaches, deep learning models like neural networks might be employed,
        though they are less common for this specific task. A neural network model could consist of 
        fully connected layers and could have a few hundred parameters, depending on the architecture 
        used. If pre-trained models are used, they would likely be based on general classification 
        tasks and fine-tuned for recidivism prediction. However, most models for this type of task 
        are not pre-trained but are instead trained from scratch on the available data.                          
    """),
    # hyperparameters=None,
    # training_error=None,
    # validation_error=None,
    # test_error=None,
    # benchmarks_comparison=None,
    limitations_shortcomings=dedent("""
        One known limitation of models built on the COMPAS dataset is their tendency to overfit the 
        training data, especially when complex models like decision trees or deep learning networks 
        are used. Overfitting occurs when a model captures not only the true patterns in the data but 
        also noise or irrelevant details, which can impair its ability to generalize to new, unseen data.
        Additionally, the COMPAS dataset is highly sensitive to biases in the data, such as those 
        related to race, sex, and prior criminal history. This can lead to models that unfairly predict 
        higher recidivism risk for certain demographic groups, reflecting the historical biases inherent
        in the criminal justice system. Another challenge is that the model may underperform in scenarios
        where the data is significantly different from the training set, resulting in poor generalization
        to other populations or jurisdictions. Furthermore, the imbalance in recidivism outcomes in the 
        dataset may lead to models that struggle with imbalanced classification tasks, where the 
        prediction of the minority class (e.g., no recidivism) is less accurate. These limitations 
        highlight the importance of carefully evaluating and addressing bias and generalization 
        issues when building and deploying predictive models on this dataset.                          
    """)
)
