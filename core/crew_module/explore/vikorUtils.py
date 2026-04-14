import json
from abc import  abstractmethod
import numpy as np
from agentops import record_action

@record_action("Vikor Method Runner")
def vikor_process_runner(
                        weights: list[float], 
                        v_values: list[float], 
                        
                        phase_3_metrics_path: str = None
                    ):
    
    decision_matrix, alternative_labels, criteria_labels = get_decision_from_json(file_path = phase_3_metrics_path)
    print("------------Vikor Process Runner------------")
    print("Decision Matrix: ", decision_matrix)
    print("Alternative Labels: ", alternative_labels)
    print("Criteria Labels: ", criteria_labels)
    print("--------------------------------------------")

    # weights must match the dimensions of the criteria
    # weights = np.array([0.2, 0.2, 0.2, 0.2, 0.2, 0.2])
    # v_values = [0.5, 0.8]
    weights = np.array(weights)
    v_values = v_values
    # cost_criteria must indicate if each metric is cost(True) or benefit(False)
    cost_criteria = [False, False, False, False, False, False] 

    my_vikor = VikorMethod(
        decision_matrix=decision_matrix, 
        criteria_weights=weights, 
        cost_criteria=cost_criteria, 
        criteria_labels=criteria_labels,
        alternative_labels=alternative_labels, 
        v_values=v_values)

    try:
        if my_vikor.solve(verbose=True):
            my_vikor_str = my_vikor.solutions_labels
            proposal_to_return = str(my_vikor_str[v_values[0]][0])
            print("-------This is used: ", proposal_to_return, "-------")
        else:
            my_vikor_str = "Error in running Vikor Method"
            proposal_to_return = my_vikor_str
            print("-------This is used: ", proposal_to_return, "-------")
    except:
        my_vikor_str = "Error(2) in running Vikor Method"
        proposal_to_return = my_vikor_str
        print("-------This is used: ", proposal_to_return, "-------")
    # print("------------Vikor Process Runner Result------------")
    # print("Vikor Method: ", my_vikor_str)
    # print("--------------------------------------------")
    # return my_vikor_str
    return proposal_to_return



def get_decision_from_json(file_path: str = None):
   
    with open(file_path) as f:
        metrics_dict = json.load(f)

    keys_to_remove = list(metrics_dict.keys())[0:2]
    for key in keys_to_remove:
        del metrics_dict[key]
    print("------------Vikor Metrics To Run------------")
    print("Metrics Dict: ", metrics_dict)
    print("--------------------------------------------")

    # print(metrics_dict.keys())
    # print("-----")
    # print(metrics_dict.values())

    decision_matrix = []
    method_names = []
    metric_names = []
    write_metric_names = True

    for method, details in metrics_dict.items():
        # print("------Method: ", method, "------")
        method_array = []
        method_names.append(method)
        for metric, value in details.items():
            if write_metric_names:
                metric_names.append(metric)
            metric_value = value["value"]
            # print("Metric: ", metric, "Value: ", metric_value)
            method_array.append(metric_value)

        if write_metric_names:
            write_metric_names = False
        decision_matrix.append(method_array)

    # print("Method Names: ", method_names)
    # print("Metric Names: ", metric_names)
    # print("Metrics 2D Array: ", decision_matrix)
    return decision_matrix, method_names, metric_names





def vikor_method(decision_matrix, weights, cost_criteria, v_values, verbose=False):
    """
        Perform the VIKOR method for multi-criteria decision-making.

        Args:
        - decision_matrix (list of lists or 2D array): The decision matrix with each sub-list representing an alternative
          and each element a criterion score.
        - weights (array): The weights for each criterion.
        - cost_criteria (list of bool): Indicates whether each criterion is a cost (True) or a benefit (False).
        - v_values (list): List of v values for the VIKOR method.
        - verbose: flag to print messages

        Returns:
        tuple: Returns S, R, and Q results, normalized decision matrix, and solutions.


        Example:
            Input parameters:
            method_A = [0.9, 800, 110]
            method_B = [0.7, 1000, 90]
            method_C = [0.6, 1100, 80]
            method_D = [0.8, 700, 60]
            decision_matrix = [method_A, method_B, method_C, method_D]
            weights = np.array([0.3, 0.4, 0.3])
            v_values = [0.5, 0.8]
            cost_criteria = [False, True, False]
            S, R, results,normalized_matrix  = vikor_method(decision_matrix, weights,cost_criteria, v_values)

            Outputs:
            S = [0.1  0.62 0.88 0.4 ]
            R = [0.1 0.3 0.4 0.3]
            results = {0.5: array([0.    , 0.6667, 1.    , 0.5256]), 0.8: array([0.    , 0.6667, 1.    , 0.441 ])}
            normalized_matrix = [[0.     0.25   0.    ]
                                 [0.6667 0.75   0.4   ]
                                 [1.     1.     0.6   ]
                                 [0.3333 0.     1.    ]]
            solutions = {0.5: [0], 0.8: [0]}


        """
    np.set_printoptions(suppress=True, precision=4)
    results = {}
    solutions = {}
    compromise_set = []

    # Convert the input list to a NumPy array
    decision_matrix = np.array(decision_matrix)

    # Calculate the best (f*) and worst (f-) values for each criterion
    f_best = decision_matrix.max(axis=0)
    f_worst = decision_matrix.min(axis=0)

    # Adjusted normalization considering cost criteria
    normalized_matrix = np.zeros(decision_matrix.shape)
    for j in range(len(cost_criteria)):
        if cost_criteria[j]:  # If it's a cost criterion
            normalized_matrix[:, j] = (decision_matrix[:, j] - f_worst[j]) / (f_best[j] - f_worst[j])
        else:  # If it's a benefit criterion
            normalized_matrix[:, j] = (f_best[j] - decision_matrix[:, j]) / (f_best[j] - f_worst[j])

    # Calculate Si for each alternative
    S = np.sum(weights * normalized_matrix, axis=1)
    R = np.max(weights * normalized_matrix, axis=1)

    S_star, S_minus = np.min(S), np.max(S)
    R_star, R_minus = np.min(R), np.max(R)

    if verbose:
        print(normalized_matrix.T)
        print("S:", S)
        print("R:", R)

    for v in v_values:
        Q = v * (S - S_star) / (S_minus - S_star) + (1 - v) * (R - R_star) / (R_minus - R_star)
        ranking = np.argsort(Q) + 1  # Add 1 to change 0-indexing to 1-indexing
        results[v] = Q

        if verbose:
            print(f"\nFor v = {v}:")
            print("Q values:", Q)
            print("Ranking (1 is best):", ranking)

        # Sort alternatives based on Q values and check C1 and C2 conditions
        sorted_indices = np.argsort(Q)
        A_prime, A_double_prime = sorted_indices[0], sorted_indices[1]

        # Checking conditions for compromise solution
        DQ = 1 / (len(Q) - 1)
        C1 = Q[A_double_prime] - Q[A_prime] >= DQ

        C2 = A_prime == np.argmin(S) or A_prime == np.argmin(R)

        if verbose:
            print("C1 (", C1, "):", Q[A_double_prime], " - ", Q[A_prime], " = ", Q[A_double_prime] - Q[A_prime], " >= ",
                  DQ)
            print("C2(", C2, "):", A_prime, " == ", np.argmin(S), ", OR ", A_prime, " == ", np.argmin(R))

        # Check C1 condition
        if C1:
            # Check C2 condition
            if C2:
                compromise_set = [A_prime]
            else:
                compromise_set = [A_prime, A_double_prime]
        else:
            M = np.max(np.where(Q - Q[A_prime] < DQ))
            compromise_set = list(range(A_prime, M + 1))
        solutions[v] = compromise_set
        if verbose:
            print("-----------------------------------")
            print("Proposed solution:", compromise_set)
            print("-----------------------------------")

    return S, R, results, normalized_matrix, solutions


# method_A = [0.9, 800, 110]  # Accuracy, Robustness, Explainability
# method_B = [0.7, 1000, 90]
# method_C = [0.6, 1100, 80]
# method_D = [0.8, 700, 60]
# decision_matrix = [method_A, method_B, method_C, method_D]
# weights = np.array([0.3, 0.4, 0.3])
# v_values = [0.5, 0.8]
# cost_criteria = [False, True, False]
# criteria_labels = ['C1', 'C2', 'C3']  # Adjust as per your criteria
# method_labels = ['Method A', 'Method B', 'Method C', 'Method D']  # Adjust as per your methods
# S, R, results, normalized_matrix, solutions = vikor_method(decision_matrix, weights, cost_criteria, v_values)


class BaseMethod:
    """
    A base class for multi-criteria decision-making methods.

    Attributes:
    decision_matrix (list of lists): The decision matrix with alternatives as rows and criteria as columns.
    criteria_weights (list of floats): The weights for each criterion. Automatically normalized if not summing up to 1.
    cost_criteria (list of bools): Indicates whether each criterion is a cost (True) or a benefit (False).
    criteria_labels (list of strings): Labels for each criterion.
    alternative_labels (list of strings): Labels for each alternative.
    """

    def __init__(self, decision_matrix: list[list],
                 criteria_weights: list[float],
                 cost_criteria: list[bool],
                 criteria_labels: list[str],
                 alternative_labels: list[str]):
        self.decision_matrix = decision_matrix

        criteria_weights = np.array(criteria_weights)
        if np.sum(criteria_weights) == 1:
            self.criteria_weights = criteria_weights
        else:
            self.criteria_weights = criteria_weights / np.sum(criteria_weights)
        self.cost_criteria = cost_criteria
        self.criteria_labels = criteria_labels
        self.alternative_labels = alternative_labels

    @abstractmethod
    def solve(self):
        pass

    @abstractmethod
    def calculate(self):
        pass


class VikorMethod(BaseMethod):
    """
    Class implementing the VIKOR method for multi-criteria decision-making.

    Inherits from BaseMethod.

    Additional Attributes:
    v_values (list of floats): List of v values for the VIKOR method.

    The VIKOR method is used to rank and select from among a set of alternatives, considering multiple criteria, and finding a compromise solution.
    """

    def __init__(self, decision_matrix: list[list], criteria_weights: list[float], cost_criteria: list[bool],
                 criteria_labels: list[str], alternative_labels: list[str], v_values: list[float]):
        super().__init__(decision_matrix, criteria_weights, cost_criteria, criteria_labels, alternative_labels)
        self.v_values = v_values
        self.solutions = None
        self.solutions_labels = None
        self.results = None
        self.S = None
        self.R = None
        self.Q = None
        self.normalized_matrix = None

        self.S_star = None
        self.S_minus = None
        self.R_star = None
        self.R_minus = None
        self.C1 = None
        self.C2 = None
        self.calculated = False

    def calculate(self, verbose=True):
        np.set_printoptions(suppress=True, precision=4)

        # Convert the input list to a NumPy array
        decision_matrix = np.array(self.decision_matrix)

        # Adjusted normalization considering cost criteria
        target_values = [1, 0, 1, 0, 0, 0]
        epsilon = 1e-10
        self.normalized_matrix = np.zeros(decision_matrix.shape)


        # 1. Convert each criterion value to its absolute difference from the target
        difference_matrix = np.abs(decision_matrix - target_values)

        # 2. Identify best (f_j*) and worst (f_j-) for each criterion
        f_star = np.min(difference_matrix, axis=0)  # For cost criteria best is min difference
        f_minus = np.max(difference_matrix, axis=0)  # For cost criteria worst is max difference

        # 3. Normalize the difference matrix
        self.normalized_matrix = (difference_matrix - f_star) / (f_minus - f_star)
        # self.normalized_matrix = (f_minus - difference_matrix) / (f_minus - f_star)

        # Calculate Si for each alternative
        self.S = np.sum(self.criteria_weights * self.normalized_matrix, axis=1)
        self.R = np.max(self.criteria_weights * self.normalized_matrix, axis=1)

        self.S_star, self.S_minus = np.min(self.S), np.max(self.S)
        self.R_star, self.R_minus = np.min(self.R), np.max(self.R)

        self.calculated = True
        self.solutions = {}
        self.results = {}
        self.solutions_labels = {}
        if verbose:
            print("-----------Calculations-----------")
            print(self.normalized_matrix.T)
            print("S:", self.S)
            print("R:", self.R)

    def solve(self, verbose=True):

        if not self.calculated:
            self.calculate(verbose=verbose)

        for v in self.v_values:
            self.Q = v * (self.S - self.S_star) / (self.S_minus - self.S_star) + (1 - v) * (self.R - self.R_star) / (
                        self.R_minus - self.R_star)
            ranking = np.argsort(self.Q) + 1  # Add 1 to change 0-indexing to 1-indexing
            self.results[v] = self.Q

            if verbose:
                print("-----------Solve-----------")
                print(f"\nFor v = {v}:")
                print("Q values:", self.Q)
                print("Ranking (1 is best):", ranking)

            # Sort alternatives based on Q values and check C1 and C2 conditions
            sorted_indices = np.argsort(self.Q)
            A_prime, A_double_prime = sorted_indices[0], sorted_indices[1]

            # Checking conditions for compromise solution
            DQ = 1 / (len(self.Q) - 1)
            self.C1 = self.Q[A_double_prime] - self.Q[A_prime] >= DQ

            self.C2 = A_prime == np.argmin(self.S) or A_prime == np.argmin(self.R)

            if verbose:
                print("C1 (", self.C1, "):", self.Q[A_double_prime], " - ", self.Q[A_prime], " = ",
                      self.Q[A_double_prime] - self.Q[A_prime],
                      " >= ",
                      DQ)
                print("C2(", self.C2, "):", A_prime, " == ", np.argmin(self.S), ", OR ", A_prime, " == ",
                      np.argmin(self.R))

            # Check C1 condition
            if self.C1:
                # Check C2 condition
                if self.C2:
                    compromise_set = [A_prime]
                else:
                    compromise_set = [A_prime, A_double_prime]
            else:
                print("\n-------------------")
                print("Q: ", self.Q)
                print("A_prime: ", A_prime)
                print("DQ: ", DQ)
                print("-------------------\n")
                try:
                    M = np.max(np.where(self.Q - self.Q[A_prime] < DQ))
                    compromise_set = list(range(A_prime, M + 1))
                except:
                    return None
                    print("Error in calculating compromise set")
                    compromise_set = [A_prime]
            self.solutions[v] = compromise_set
            # Convert index positions to method names
            compromise_set_names = [self.alternative_labels[index] for index in compromise_set]
            self.solutions_labels[v] = compromise_set_names
            if verbose:
                print("-----------------------------------")
                print("Proposed solution:", compromise_set_names)
                print("-----------------------------------")

        return self.S, self.R, self.results, self.normalized_matrix, self.solutions

    # def get_radar_plot(self, normalized=True):
    #     if self.calculated:
    #         plot_radar(self.decision_matrix, self.criteria_labels, self.alternative_labels, normalized=normalized)
    #     else:
    #         print("The method was not calculated yet. Please execute .calculate or . solve")

    # def get_scatter_plot(self):
    #     if self.calculated:
    #         plot_scatter_s_vs_r(self.S, self.R, self.alternative_labels)
    #     else:
    #         print("The method was not calculated yet. Please execute .calculate or . solve")

    # def get_q_values_plot(self):
    #     if self.calculated:
    #         plot_q_values(self.results, self.alternative_labels, self.v_values)
    #     else:
    #         print("The method was not calculated yet. Please execute .calculate or . solve")

    # def get_s_r_values_plot(self):
    #     if self.calculated:
    #         plot_s_r_values(self.S, self.R, self.alternative_labels)
    #     else:
    #         print("The method was not calculated yet. Please execute .calculate or . solve")

    def get_all_plots(self, normalized=True):
        if self.calculated:
            # self.get_s_r_values_plot()
            # self.get_q_values_plot()
            # self.get_scatter_plot()
            # self.get_radar_plot(normalized=normalized)
            pass
        else:
            print("The method was not calculated yet. Please execute .calculate or . solve")

