# cisc839-assignment-2 - regression and survival analysis using agentic pr dataset

[![GitHub](https://img.shields.io/badge/GitHub-cisc839--assignment--2-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/elsayedelmandoh/cisc839-assignment-2)
[![X](https://img.shields.io/badge/X-1DA1F2?style=for-the-badge&logo=x&logoColor=white)](https://x.com/aangparker)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/elsayed-elmandoh-b5849a1b8/)

## table of contents

- [overview](#overview)
- [key features](#key-features)
- [setup](#setup)
- [usage](#usage)
- [deliverables](#deliverables)
- [results](#results)
- [references](#references)
- [contributing](#contributing)
- [author](#author)

## overview

this assignment analyzes github pull requests authored by ai coding agents vs human developers using regression and survival analysis techniques.

**key finding:** ai-authored prs merge **79.5% faster** than human-authored prs (p < 0.001, 95% ci: -81.1% to -77.7%)

the analysis uses the aidev dataset from the msr 2026 mining challenge, containing 27,640 prs with 81.6% ai-authored and 18.4% human-authored.

### key features

- **part 1 (10%):** paper review - review of "using survival models to estimate user engagement in online experiments"
- **part 2 (45%):** ols regression with log-transformed outcome, robust standard errors (hc3), vif multicollinearity checks, breusch-pagan heteroskedasticity test
- **part 3 (15%):** survival analysis design (kaplan-meier curves, cox proportional hazards regression)
- **part 4 (30%):** genai-augmented reanalysis with documented ai prompts and model improvements
- **bonus (+1):** non-trivial analytical mistake identification (variable naming error)

### setup

#### 0. prerequisites

- [git](https://git-scm.com/)
- [anaconda](https://www.anaconda.com/) or miniconda
- python 3.12

#### 1. clone the repository

```bash
git clone https://github.com/elsayedelmandoh/cisc839-assignment-2
cd cisc839-assignment-2
```

#### 2. create conda environment

```bash
conda create -n dataqueens python=3.12 -y
conda activate dataqueens
pip install -r requirements.txt
```

#### 3. environment variables

create a `.env` file at the project root (see `.env.example` for required keys):

```bash
HF_TOKEN=your_huggingface_token_here
```

a huggingface token is required to download the aidev-pop dataset in `00-quickstart.ipynb`.

### usage

run the notebooks in order:

```bash
jupyter notebook
```

| notebook | task |
|----------|------|
| 01-part2-variables-definition.ipynb | define outcome and predictor variables |
| 02-part2-eda.ipynb | exploratory data analysis + visualizations |
| 03-part2-model-choice-justification.ipynb | justify ols with log transform |
| 04-part2-statistical-testing.ipynb | statistical tests (mann-whitney) |
| 05-part2-hypothesis-and-diagnostics.ipynb | hypothesis testing + diagnostics |
| 06-part2-additional-controls-and-robustness.ipynb | robustness checks (interaction, se comparison) |
| 07-part2-results-and-summary.ipynb | results summary + coefficient plot |
| 08-part3-task-1-propose-an-analytical-question.ipynb | propose survival question |
| 09-part3-task-2-describe-design-of-the-survival-analysis.ipynb | design survival analysis |
| 10-part3-task-3-discuss-limitations.ipynb | discuss limitations |
| 11-part4-genai-augmented-reanalysis.ipynb | document ai prompts and improvements |
| 12-bonus.ipynb | identify ai analytical mistake (+1 point) |

### deliverables

```
- **report pdf:** docs/02-deliverables/A2_Report_elmandoua_elsayed.pdf (4-page, font 11)
- **replication file:** docs/02-deliverables/A2_Replication_elmandoua_elsayed.zip
    - **excel file:** docs/02-deliverables/A2_AI_Prompts_elmandoua_elsayed.xlsx
    - notebooks/ - complete analysis notebooks (01-12)
    - src/ - source code (settings.py, helper.py)
```

### results

**regression model:**
- r-squared: 0.167
- agent coefficient: -1.5829 (robust se: 0.0415)
- % change: -79.5% faster merge time (95% ci: -81.1% to -77.7%)

### references

chandar, p., et al. (2022). using survival models to estimate user engagement in online experiments. www 2022.    
full references are in [`docs/00-assignment2/01-references.md`](docs/00-assignment2/01-references.md).

## contributing

contributions are welcome. to contribute:

1. fork the repository.
2. create a branch (`git checkout -b feature/my-change`).
3. commit with clear messages (`git commit -m 'add some feature'`).
4. push to your fork (`git push origin feature/my-change`).
5. open a pull request.

## Author

developed by

* elsayed elmandoh - nlp/llm engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
