import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from aif360.datasets import AdultDataset
import numpy as np
sns.set(style="darkgrid")


def convert_numeric_to_string(df, protected_attribute_names, privileged_protected_attributes,
                              unprivileged_protected_attributes):
    """
    Converts numeric values of protected attributes to string labels.

    Parameters:
    df (pd.DataFrame): Dataframe containing the dataset.
    protected_attribute_names (list of str): List of protected attribute names.
    privileged_protected_attributes (list of np.array): List of arrays representing privileged attribute values.
    unprivileged_protected_attributes (list of np.array): List of arrays representing unprivileged attribute values.
    """
    for attribute, privileged_values, unprivileged_values in zip(protected_attribute_names,
                                                                 privileged_protected_attributes,
                                                                 unprivileged_protected_attributes):
        df[attribute] = df[attribute].apply(lambda x: 'Privileged' if np.isin(x, privileged_values) else 'Unprivileged')


def plot_distribution_by_attributes(df, attributes, output_dir):
    """
    Plots the distribution of multiple given attributes in a single figure.

    Parameters:
    df (pd.DataFrame): Dataframe containing the dataset.
    attributes (list of str): The sensitive attributes to plot.
    output_dir (str): Directory to save the plot.
    """
    plt.figure(figsize=(15, 8))
    attribute_percentages = {}
    for attribute in attributes:
        counts = df[attribute].value_counts(normalize=True) * 100
        attribute_percentages[attribute] = counts

    percentages_df = pd.DataFrame(attribute_percentages)
    percentages_df.plot(kind='bar', figsize=(15, 8), colormap='viridis')
    plt.title('Distribution by Sensitive Attributes')
    plt.xlabel('Categories')
    plt.ylabel('Percentage')
    plt.xticks(rotation=45)
    plt.tight_layout()
    output_path = os.path.join(output_dir, 'distribution_by_attributes.png')
    plt.savefig(output_path)
    plt.close()


def plot_outcome_distribution(df, sensitive_attrs, output_dir, outcome_attr='income-per-year', positive_outcome=1):
    """
    Plots the distribution of outcomes by multiple given sensitive attributes in a figure with two subplots.
    Each subplot shows the difference between the income per year for the privileged and unprivileged groups.

    Parameters:
    df (pd.DataFrame): Dataframe containing the dataset.
    sensitive_attrs (list of str): The sensitive attributes to group by.
    output_dir (str): Directory to save the plot.
    outcome_attr (str): The outcome attribute (e.g., income).
    positive_outcome (str): The value of the outcome considered as positive.
    """
    fig, axes = plt.subplots(1, 2, figsize=(20, 8), sharey=True)
    if outcome_attr in df.columns:
        for i, sensitive_attr in enumerate(sensitive_attrs):
            outcome_groups = df.groupby([sensitive_attr, outcome_attr]).size().unstack(fill_value=0).rename(
                columns={0: '<=50K', 1: '>50K'})
            percentages = (outcome_groups.div(outcome_groups.sum(axis=1), axis=0) * 100).reset_index()
            percentages = percentages.melt(id_vars=sensitive_attr, var_name='Income Level', value_name='Percentage')
            sns.barplot(data=percentages, x='Income Level', y='Percentage', hue=sensitive_attr, palette='viridis',
                        ax=axes[i], errorbar=None)
            axes[i].set_title(f'Income Distribution by {sensitive_attr.capitalize()}')
            axes[i].set_xlabel('Income Level')
            axes[i].set_ylabel('Percentage')
            axes[i].legend(title=sensitive_attr.capitalize())

        plt.tight_layout()
        output_path = os.path.join(output_dir, 'outcome_distribution_by_sensitive_attributes.png')
        plt.savefig(output_path)
    else:
        print(f"Column '{outcome_attr}' not found in the dataframe.")
    plt.close()


def plot_positive_outcome_rate(df, sensitive_attr, output_dir, outcome_attr='income-per-year', positive_outcome='>50K'):
    """
    Plots the rate of positive outcomes by a given sensitive attribute.

    Parameters:
    df (pd.DataFrame): Dataframe containing the dataset.
    sensitive_attr (str): The sensitive attribute to group by.
    output_dir (str): Directory to save the plot.
    outcome_attr (str): The outcome attribute (e.g., income).
    positive_outcome (str): The value of the outcome considered as positive.
    """
    plt.figure(figsize=(10, 5))
    if outcome_attr in df.columns:
        positive_outcomes = df[df[outcome_attr] == positive_outcome].groupby(sensitive_attr).size() / df.groupby(
            sensitive_attr).size()
        positive_outcomes.plot(kind='bar', color='orange')
        plt.title(f'Proportion of {outcome_attr.capitalize()} = {positive_outcome} by {sensitive_attr.capitalize()}')
        plt.xlabel(sensitive_attr.capitalize())
        plt.ylabel('Proportion of Positive Outcomes')
        plt.xticks(rotation=45)
        output_path = os.path.join(output_dir, f'positive_outcome_rate_by_{sensitive_attr}.png')
        plt.savefig(output_path)
    else:
        print(f"Column '{outcome_attr}' not found in the dataframe.")
    plt.close()


def plot_histogram_by_group(df, attribute, group_attribute, output_dir, bins=20):
    """
    Plots a histogram of a given attribute, separated by group.

    Parameters:
    df (pd.DataFrame): Dataframe containing the dataset.
    attribute (str): The attribute to plot.
    group_attribute (str): The group to separate the histogram by.
    output_dir (str): Directory to save the plot.
    bins (int): Number of bins for the histogram.
    """
    plt.figure(figsize=(10, 5))
    groups = df[group_attribute].unique()
    for group in groups:
        df[df[group_attribute] == group][attribute].plot(kind='hist', alpha=0.5, label=group, bins=bins)
    plt.title(f'{attribute.capitalize()} Distribution by {group_attribute.capitalize()}')
    plt.xlabel(attribute.capitalize())
    plt.ylabel('Frequency')
    plt.legend()
    output_path = os.path.join(output_dir, f'histogram_{attribute}_by_{group_attribute}.png')
    plt.savefig(output_path)
    plt.close()

# Load the dataset
adult = AdultDataset()
adult_df, _ = adult.convert_to_dataframe()



# Convert numeric protected attributes to string labels
convert_numeric_to_string(adult_df, adult.protected_attribute_names, adult.privileged_protected_attributes,
                          adult.unprivileged_protected_attributes)

# Define output directory
output_dir = 'plots2'
os.makedirs(output_dir, exist_ok=True)

sensitive_attributes = adult.protected_attribute_names

# Plot the distribution by sensitive attributes
plot_distribution_by_attributes(adult_df, sensitive_attributes, output_dir)

# Plot the outcome distribution by sensitive attributes
plot_outcome_distribution(adult_df, sensitive_attributes, output_dir)
# plot_outcome_distribution(adult_df, 'race', output_dir)

# Plot the positive outcome rate by sensitive attributes
# plot_positive_outcome_rate(adult_df, 'sex', output_dir)
# plot_positive_outcome_rate(adult_df, 'race', output_dir)
#
# # Plot histogram by group (e.g., hours-per-week by sex)
# plot_histogram_by_group(adult_df, 'hours-per-week', 'sex', output_dir)

# print(adult_df['income-per-year'])
