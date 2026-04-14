from core.env_module.assets.use_cases.cards.german_credit_cards import german_credit_use_case_card, german_credit_data_card, german_credit_model_card
from core.env_module.assets.use_cases.use_case_classes import CreditUseCase
useCaseParameters = {
    "use_case_folder": "German Credit Use Case Tests",
    "use_case_name" : "WillNotBeUsed",

    "agentops_tags" : ["German Credit Full Process"],
    "system_under_test" : {
        "stage" : "Develop",
        "entities" : ['Data', 'Model'],
        "characteristics" : ['pre-processing', 'in-processing']
    },
    "cards" : {
        "use_case_card" : german_credit_use_case_card,
        "data_card" : german_credit_data_card,
        "model_card" : german_credit_model_card
    },
    "use_case" : CreditUseCase(),
    "modules_to_run" : {
        "identify": False,
        "assess": True,
        # "assess": False,
        "explore": True,
        # "explorePhases": [False, False, False, False, False, False],
        # "explorePhases": [False, True, True, True, True, True],
        "explorePhases": [True, True, True, True, True, True],
        # "enhance": False,
        "enhance": True,
    }, 
    "vikor" : {
        "weights" : [0.2, 0.2, 0.2, 0.2, 0.2, 0.2],
        "v_values" : [0.5, 0.8]
    },
    "verbose": False

}