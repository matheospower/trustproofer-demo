# Trustproofer

Trustproofer is a multi-agent framework for the Trustworthiness Optimization Process (TOP): Identify, Assess, Explore, and Enhance. It builds a knowledge graph from TAI card inputs and runs stage-specific agent workflows to propose and evaluate trustworthiness improvement methods.

## Project Status

This repository is currently a research/prototype codebase under active iteration. Interfaces, outputs, and workflow details can change between commits.

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Repository Structure](#repository-structure)
- [Prerequisites](#prerequisites)
- [Environment Variables](#environment-variables)
- [Installation](#installation)
- [Dataset Setup](#dataset-setup)
- [Usage](#usage)
- [Outputs](#outputs)
- [Example Outputs](#example-outputs)
- [Security and Responsible Use](#security-and-responsible-use)
- [Contributing](#contributing)
- [Pre-release Checklist](#pre-release-checklist)
- [License](#license)

## Overview

- Implements the TOP lifecycle with modular stage orchestration.
- Supports predefined use cases via dictionaries and run files.
- Uses Neo4j for graph storage and CrewAI-based agent workflows.
- Stores detailed per-stage logs and final outputs in `core/taskOutputs/`.

## Architecture

1. Load use case dictionary and card inputs.
2. Initialize system-under-test state and Neo4j connections.
3. Execute selected TOP modules and explore phases.
4. Persist logs, task outputs, and final reports.

![Trustproofer architecture](./images/%5B6_7%5D%20TP_new_architecture.png)

## Repository Structure

- `core/config`: Connection and output path configuration.
- `core/crew_module`: TOP stage implementations (identify, assess, explore, enhance).
- `core/env_module`: Cards, use case classes, and environment assets.
- `core/graph_module`: Knowledge graph experimentation and utilities.
- `core/tai_process`: Entry point (`app.py`), run files, and dictionaries.
- `core/taskOutputs`: Historical run artifacts.
- `data/datasets`: Dataset directory skeleton and setup notes.
- `images`: Example screenshots used in this README.

## Prerequisites

- Python `3.10`
- A running Neo4j instance reachable from your machine
- Access to an LLM provider (current config defaults to OpenAI-compatible API)
- Installed dependencies from `requirements.txt`

## Environment Variables

Create a local `.env` (never commit it) using `core/template.env` as a base.

| Variable | Required | Description |
| --- | --- | --- |
| `AGENTOPS_API_KEY` | yes | AgentOps key used for run monitoring. |
| `OPENAI_MODEL_NAME` | yes | Model name used by `default_llm` in `core/config/connections_config.py`. |
| `OPENAI_API_KEY` | yes | API key for the model provider configured in code. |
| `NEO4J_URI` | yes | Neo4j URI, for example `bolt://127.0.0.1:7687`. |
| `NEO4J_USERNAME` | yes | Neo4j username. |
| `NEO4J_PASSWORD` | yes | Neo4j password. |
| `NEO4J_DATABASE` | yes | Neo4j database name. |
| `CORE_ABSOLUTE_PATH` | yes | Absolute path ending in `.../core/`. |
| `VENV` | yes | Python executable path used by run scripts. |
| `USE_CASE_FOLDER` | runtime | Set by app/run scripts based on dictionary values. |
| `EXAMPLE_NAME` | runtime | Set per run as the test name. |
| `VIKOR_NAME` | runtime | Set when running VIKOR-only workflows. |

## Installation

```bash
python3.10 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Dataset Setup

The repository keeps dataset directory structure under `data/datasets` but does not include dataset payload files for public release hygiene.

1. Read `data/datasets/how_to_use_description.txt`.
2. Download the required public datasets from their original sources.
3. Place files under the expected subdirectories (for example `adult`, `german`, `Retation`).

## Usage

Main entry point:

```bash
python core/tai_process/app.py --use_case_file adultUseCaseDictionary --use_case_name_main "AdultUseCase Test - 1"
```

### Batch runners

Use-case-specific runner scripts live in:

- `core/tai_process/run_files/adult_use_case_run_files/`
- `core/tai_process/run_files/compass_use_case_run_files/`
- `core/tai_process/run_files/german_use_case_run_files/`

Each folder includes:

- `runTests.py`: Runs one or multiple end-to-end TOP executions.
- `runVikors.py`: Runs VIKOR-only sweeps from dictionary sets.

### Dictionaries

Use case dictionaries in `core/tai_process/dictionaries/` define:

- `use_case_folder`
- `agentops_tags`
- `system_under_test`
- `cards`
- `modules_to_run`
- `vikor`
- `verbose`

## Outputs

Outputs are written under:

- `core/taskOutputs/<USE_CASE_FOLDER>/<EXAMPLE_NAME>/`

Typical structure includes:

- Stage folders (`identify`, `assess`, `explore`, `enhance`)
- `final_outputs/`
- Optional `VikorTests/` when VIKOR-only runs are executed

## Example Outputs

The following screenshots show representative outputs generated during the Trustproofer workflow:

- Use case summary:
  ![Use case summary](./images/%5B6_8%5D%20TP_use_case_summary.png)
- Assessment analysis:
  ![Assessment analysis](./images/%5B6_9%5D%20TP_assessment_analysis.png)
- Applicable methods:
  ![Applicable methods](./images/%5B6_10%5D%20TP_applicable_methods.png)
- Metric report:
  ![Metric report](./images/%5B6_11%5D%20TP_metric_report.png)
- Proposed solution:
  ![Proposed solution](./images/%5B6_12%5D%20TP_proposed_solution.png)

## Security and Responsible Use

- Do not commit `.env`, API keys, or service credentials.
- This project can process sensitive attributes depending on dataset selection; validate legal and policy requirements before publishing derived outputs.
- Treat logs and generated artifacts as potentially sensitive if they include prompts, model responses, or identifiers.

## Contributing

Contributions are welcome via pull requests and issues.

- Open an issue for major changes before implementation.
- Keep changes scoped and document behavior changes in README/docs when needed.
- Include reproducible run instructions for workflow changes.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
