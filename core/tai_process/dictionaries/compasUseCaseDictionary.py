from core.env_module.assets.use_cases.cards.compas_cards import compas_use_case_card, compas_data_card, compas_model_card
from core.env_module.assets.use_cases.use_case_classes import CriminalUseCase

useCaseParameters = {
    "use_case_folder": "Compass Use Case Tests",
    "use_case_name" : "WillNotBeUsed",

    "agentops_tags" : ["Compas Full Process"],
    "system_under_test" : {
        "stage" : "Design",
        "entities" : ['Data'],
        "characteristics" : ['pre-processing']
    },
    "cards" : {
        "use_case_card" : compas_use_case_card,
        "data_card" : compas_data_card,
        "model_card" : compas_model_card
    },
    "use_case" : CriminalUseCase(),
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