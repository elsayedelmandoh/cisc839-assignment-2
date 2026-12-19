# CISC839 Assignment 2 - Regression and Survival Analysis Using Agentic PR Dataset

## Table of Contents

- [Overview](#overview)
- [Key features](#key-features)
- [Setup](#setup)
- [Usage](#usage)
- [Deliverables](#deliverables)
- [Results](#results)
- [References](#references)
- [Contributing](#contributing)
- [Author](#author)

## Overview

This assignment analyzes GitHub pull requests authored by AI coding agents vs human developers using regression and survival analysis techniques.

**Key finding:** AI-authored PRs merge **79.5% faster** than human-authored PRs (p < 0.001, 95% CI: -81.1% to -77.7%)

The analysis uses the AIDev dataset from the MSR 2026 mining challenge, containing 27,640 PRs with 81.6% AI-authored and 18.4% human-authored.

### Key features

- **Part 1 (10%):** Paper review - review of "Using Survival Models to Estimate User Engagement in Online Experiments"
- **Part 2 (45%):** OLS regression with log-transformed outcome, robust standard errors (HC3), VIF multicollinearity checks, Breusch-Pagan heteroskedasticity test
- **Part 3 (15%):** Survival analysis design (Kaplan-Meier curves, Cox proportional hazards regression)
- **Part 4 (30%):** GenAI-augmented reanalysis with documented AI prompts and model improvements
- **Bonus (+1):** Non-trivial analytical mistake identification (variable naming error)

### Setup

#### 0. Prerequisites

- [Git](https://git-scm.com/)
- [Anaconda](https://www.anaconda.com/) or Miniconda
- Python 3.12

#### 1. Clone the repository

```bash
git clone https://github.com/elsayedelmandoh/cisc839-merge-time-of-agentic-pull-requests
cd cisc839-assignment-2
```

#### 2. Create conda environment

```bash
conda create -n dataqueens python=3.12 -y
conda activate dataqueens
pip install -r requirements.txt
```

#### 3. Environment variables

Create a `.env` file at the project root (see `.env.example` for required keys):

```bash
HF_TOKEN=your_huggingface_token_here
```

A Hugging Face token is required to download the AIDev-pop dataset in `00-quickstart.ipynb`.

### Usage

Run the notebooks in order:

```bash
jupyter notebook
```

| Notebook | Task |
|----------|------|
| 01-part2-variables-definition.ipynb | Define outcome and predictor variables |
| 02-part2-eda.ipynb | Exploratory data analysis + visualizations |
| 03-part2-model-choice-justification.ipynb | Justify OLS with log transform |
| 04-part2-statistical-testing.ipynb | Statistical tests (Mann-Whitney) |
| 05-part2-hypothesis-and-diagnostics.ipynb | Hypothesis testing + diagnostics |
| 06-part2-additional-controls-and-robustness.ipynb | Robustness checks (interaction, SE comparison) |
| 07-part2-results-and-summary.ipynb | Results summary + coefficient plot |
| 08-part3-task-1-propose-an-analytical-question.ipynb | Propose survival question |
| 09-part3-task-2-describe-design-of-the-survival-analysis.ipynb | Design survival analysis |
| 10-part3-task-3-discuss-limitations.ipynb | Discuss limitations |
| 11-part4-genai-augmented-reanalysis.ipynb | Document AI prompts and improvements |
| 12-bonus.ipynb | Identify AI analytical mistake (+1 point) |

### Deliverables

```
- **report pdf:** docs/02-deliverables/A2_Report_elmandoua_elsayed.pdf (4-page, font 11)
- **replication file:** docs/02-deliverables/A2_Replication_elmandoua_elsayed.zip
    - **excel file:** docs/02-deliverables/A2_AI_Prompts_elmandoua_elsayed.xlsx
    - notebooks/ - complete analysis notebooks (01-12)
    - src/ - source code (settings.py, helper.py)
```

### Results

**Regression model:**
- R-squared: 0.167
- Agent coefficient: -1.5829 (robust SE: 0.0415)
- % change: -79.5% faster merge time (95% CI: -81.1% to -77.7%)

### References

Chandar, P., et al. (2022). Using Survival Models to Estimate User Engagement in Online Experiments. WWW 2022.    
Full references are in [`docs/00-assignment2/01-references.md`](docs/00-assignment2/01-references.md).

## Kaggle Notebook

Kaggle notebook: https://www.kaggle.com/code/elsayedelmandoh/agentic-pr-merge-time-regression-survival - the OLS regression with HC3 robust errors, the diagnostics and the survival analysis, run end to end on Kaggle.

## Contributing

Contributions are welcome. To contribute:

1. Fork the repository.
2. Create a branch (`git checkout -b feature/my-change`).
3. Commit with clear messages (`git commit -m 'add some feature'`).
4. Push to your fork (`git push origin feature/my-change`).
5. Open a pull request.

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
