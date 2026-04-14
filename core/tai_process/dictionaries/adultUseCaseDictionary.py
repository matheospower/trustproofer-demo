from core.env_module.assets.use_cases.cards.adult_cards import adult_use_case_card, adult_data_card, adult_model_card
from core.env_module.assets.use_cases.use_case_classes import AdultUseCase

useCaseParameters = {
    "use_case_folder": "Adult Use Case Tests",
    "use_case_name" : "ThisWillNotBeUsed",

    # "agentops_tags" : ["Deploy - Adult Full Process - Data|Model - All - GPT4o:Mini"],
    "agentops_tags" : ["Design - Adult Full Process - GPT4o:Mini"],

    "system_under_test" : {
        # "stage" : "Deploy",
        # "entities" : ['Data', 'Model'],
        # "characteristics" : ['pre-processing', 'in-processing', 'post-processing']
        "stage" : "Design",
        "entities" : ['Data'],
        "characteristics" : ['pre-processing']
    },
    "cards" : {
        "use_case_card" : adult_use_case_card,
        "data_card" : adult_data_card,
        "model_card" : adult_model_card
    },
    "use_case" : AdultUseCase(),
    "modules_to_run" : {
        "identify": False,
        "assess": True,
        # "assess": False,
        # "explore": True,
        # "explorePhases": [False, False, False, False, False, False],
        # "explorePhases": [False, False, False, True, True, True],
        "explorePhases": [True, True, True, True, True, True],
        # "enhance": False,
        "enhance": True,
    }, 
    "vikor" : {
        "weights" : [0.2, 0.2, 0.2, 0.2, 0.2, 0.2],
        # "v_values" : [0.5, 0.8]
        "v_values" : [1, 0.8]
    },
    "verbose": False
}