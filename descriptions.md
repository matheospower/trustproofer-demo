 # Additional Documentation for Trustproofer Code

## Main Directory Structure

Trustproofer
- core
- data
- experiments

### Core
This directory contains the main code that implements the Trustproofer framework. It includes all agents, tools, and code blocks required to load and communicate card and Knowledge Graph (KG) data.

### Data
This folder hosts demonstration use case datasets as well as the Excel files for method cards loaded into the KG.

### Experiments
This currently empty directory is intended to include scripts for running various experiments on the use-cases, along with their results (agent outputs, graphs, and reports).

## Data

This directory splits into two subdirectories: Cards and Datasets. The first one contains Fairness Methods Cards (information about specific methods of fairness, not limited to AIF360) and Card Descriptions (descriptions and accepted values for the documentation fields of the methods) in Excel files. The second includes datasets for use cases that demonstrate Trustproofer's capabilities. These datasets are used in other parts of the framework.

*Note:* Currently, only the adult use case cards are implemented and correctly recorded.

## Core Directory Structure

The core directory compormises of:
- config
- crew_module
- env_module
- graph_module
- tai_process
- utils

All those direcotries contain code nessesary for running the Trustproofer framework. 

 Sure! Here are the rephrased descriptions:

### Config
Currently, this directory contains configuration details related to the Knowledge Graph (KG). However, it should be expanded to include configurations for the Large Language Model (LLM) using Ollama as well.

We import the necessary libraries from Langchain and provide the values required to connect with the Neo4j KG. Additionally, we initialize the embeddings model through Ollama, which is utilized to create method node embeddings that are later employed within the KG.

### Utils
This directory comprises helper functions primarily associated with the KG. It was designed to dynamically load information from Method Cards into the KG and retrieve data while formatting strings appropriately. These functions serve as an interface for constructing the required KG and retrieving specific information.

### Graph Module
This module is crucial for the initial setup of the KG used by the agents. It should be executed once to configure the KG based on the Method Cards, or whenever there are updates to the cards. Currently, the self-hosted Neo4j KG runs the latest version of the cards, so there's no need to run this code at present.

The `custom_classes.py` file defines a custom class called SimpleMethod, representing a single Method entry from the Method Cards. This is further broken down into four additional classes: MethodOverview, MethodLifecycle, MethodImplementation, and Metric, each containing relevant information from the cards. These classes also include functions to create the KG.
The `method_loading.py` file handles loading data from Excel files and creating instances of these classes.
The `running_code.py` file acts as a script for loading methods and storing them in the KG.
The `vector_testing.py` file includes testing code for generating embeddings for the methods within the KG, with the first ~40 lines executing the current method of creating embeddings in the KG.

### Env Module

This directory creates custom classes to instantiate TAI cards (`card_impl` directory) and contains demonstration use case cards in the `assets` directory.

- **Assets/Use Cases/Cards:** Contains the use case cards in respective files for each use case.
  - *Note:* Currently, only the adult use case cards are implemented and correctly recorded.

- **Datasets.py:** Loads datasets of the use cases into custom classes used in other files.
- **Dataset_plots.py:** Includes functions to plot graphs about generated metrics.
- **Use_case_classes.py:** Compiles all information from a specific use case into an interactive class. It contains data from the specific use case cards and, upon initialization, runs a simple AI pipeline that updates the metric fields of the Model card. Additionally, the class has functions triggered by agent tools to test trustworthiness methods and retrieve information from the cards.

### Crew Module
#### CrewAI lib

##### Tools Directory

This directory incorporates all tools used by the agents, as well as functions that apply certain trustworthiness methods.

- **Method_impl:** Contains implementations of AIF360 methods in custom wrapper classes (one file for pre/in/post-processing algorithms) and `aif360_impl.py` to create a pipeline for the AI system lifecycle, injecting appropriate trustworthiness methods.

The details of the tools used by agents are not analyzed in this document but can be reviewed through the Python files.

##### Task Directory

This directory is partially inactive because task implementations were moved into each stage's respective directory. The `card_tasks.py` file created tasks for the Identify stage using the aforementioned card agents. Additionally, tasks included in this directory served as blueprints for the tasks of each stage.

##### Agents Directory

- **Agents.py:** Contains all agents currently used in the Trustproofer implementation. This file was developed as classes that can be instantiated without initial arguments and use their respective functions to return specific agents. Multiple classes are present, including generic ones such as `TAssistants` (generic assistance agents), `TExperts` (experts in trustworthiness characteristics), `KnowledgeWorkers` (experts on KG interactions), and one class for each stage (currently for Assess and Identify). Detailed descriptions of each agent can be found within the file.
- **Card_agents.py:** Contains agents used to collect information from users and export it in JSON format to be recorded in cards. These agents could create a simple chatbot that collects user information, although they are currently not used because the Identify stage is not implemented.

#### TOP Stages (Identify, Assess, Explore)

Each of these directories includes one file for crews and one for tasks specific to each stage. The aforementioned agents and tools are referenced to create various tasks for each stage, which are then grouped into multiple crews representing the entire stage.


### TAI Process Module

Finally, this module includes `app.py`, where the framework runs. First, the `UseCaseClass` is created along with the SUT entity (sent to the KG). Designated functions for each stage can be run sequentially or individually to execute the stages of the Trustworthiness Optimization Process (TOP).

This documentation provides an overview of the structure and key components within the Trustproofer framework. For more detailed information, refer to the specific Python files mentioned.
