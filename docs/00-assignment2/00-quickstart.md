# Assignment 2: Regression and Survival Analysis using Agentic PR dataset

As mentioned in class, we moved the task 4 from A1 to A2 (part 2), so first part of this assignment is about performance regression analysis specifically focusing on review efforts. The second part of the task is about perform survival analysis, including hypothesis tests, KM curve plotting and survival modeling.

## Dataset

Same as A1, the source of dataset is a dataset of GitHub pull requests (PRs) containing contributions authored either by human developers or AI coding agents. Information about this dataset can be accessed from: 

- Mining Challenge - [link](https://2026.msrconf.org/track/msr-2026-mining-challenge#Call-for-Mining-Challenge-Papers)

AIDev dataset preprint available:
- The Rise of AI Teammates in Software Engineering (SE) 3.0: How Autonomous Coding Agents Are Reshaping Software Engineering 
- [arxiv: paper](https://arxiv.org/abs/2507.15003)
- [view pdf](https://arxiv.org/pdf/2507.15003)
- [HuggingFace Dataset](https://huggingface.co/datasets/hao-li/AIDev)

How to Participate in the Challenge: First, familiarize yourself with the AIDev dataset:   
The details about the AIDev infrastructure and the data are provided in our [preprint](https://arxiv.org/abs/2507.15003)

- The dataset can be downloaded from either [Hugging Face](https://huggingface.co/datasets/hao-li/AIDev) or [Zenodo](https://zenodo.org/records/16919272).

- GitHub [example code & notebooks](https://github.com/SAILResearch/AI_Teammates_in_SE3)

- An example Jupyter notebook demonstrating how to load and analyze the dataset is available [here](https://github.com/SAILResearch/AI_Teammates_in_SE3/blob/main/analysis/load_AIDev.ipynb), you can also open it directly in [Google Colab](https://colab.research.google.com/github/SAILResearch/AI_Teammates_in_SE3/blob/main/analysis/load_AIDev.ipynb).


## Deliverables

Submit the following:

A PDF Report (4 pages maximum, font 11) that includes your answer to all tasks in this assignment.

A replication package that allows us to reproduce your analysis and validate your usage of AI. This package should include:

- Runnable code supporting your report (Jupyter notebook or script)
- An Excel file documenting the prompts you used during this assignment. The file should contain three columns: Purpose (the task the prompt was used for), Prompt (exact prompt you submitted to the AI tool), How you used it (How the AI response influenced your report)

## Part 1: Paper Review (10%)

AI usage: You cannot use GenAI tools to generate the review, but you could use it to polish the written of your response.

Select one paper from the list below and write a short review.

- Samoladas, Ioannis, Lefteris Angelis, and Ioannis Stamelos. "Survival analysis on the duration of open source projects." Information and Software Technology 52.9 (2010): 902-922.
- Yu, Yue, et al. "Wait for it: Determinants of pull request evaluation latency on github." 2015 IEEE/ACM 12th working conference on mining software repositories. IEEE, 2015.
- Perez-Sanchez, V. Raul, et al. "The what, where, and why of Airbnb price determinants." Sustainability 10.12 (2018): 4596.
- Chandar, Praveen, et al. "Using survival models to estimate user engagement in online experiments." Proceedings of the ACM Web Conference 2022.

Your review should answer the following questions using your own words:

1. What are the main analytical questions answered in this paper? Do you think these are well-formulated analytical questions? Explain your reasoning.
2. How the authors design and perform the regression or survival analysis?
3. What are the two most critical limitations of the study around the design of the regression or survival analysis?

Mining challenge PDF available:
- AIDev: Studying AI Coding Agents on GitHub
- [github](https://github.com/SAILResearch/AI_Teammates_in_SE3/blob/main/AIDev_Challenge.pdf)


## Part 2: Regression Analysis for Review Effort (45%)

AI usage: In this part, you will implement a regression analysis pipeline with minimal AI assistance. You may use generative AI tools only for small coding help or clarifying concepts.

Use regression analysis to examine whether PRs authored by AI coding agents are associated with higher or lower review effort compared with human-authored PRs.

Specifically, you should:

- Clearly define your outcome variable (review effort) and predictor variables
- Justify your model choice (e.g., linear, logistic, mixed model, or other)
- Explain how variables are encoded and any preprocessing steps
- Interpret the regression results and answer the raised analytical question.

Also write a short paragraph summarizing: 1) the key findings from your analysis, and 2) the main limitations of your model and assumptions.

Note: A simple "run one regression and report the coefficients" approach is insufficient for full marks. High-quality work should demonstrate thoughtful model specification, inclusion of relevant predictors and control variables, appropriate feature engineering, systematic assumption checking, and critical interpretation of results.

To clarify expectations, the depth of analysis will significantly affect your score:

- 90-100% (Excellent): Well-justified model design with multiple relevant predictors and controls, thoughtful feature engineering, clear assumption checking, and insightful interpretation. Covered all required analysis components.
- 75-89% (Good): Reasonable multi-variable regression with some justification and interpretation. Includes basic diagnostics, but depth or rigor is limited. Covered all required analysis components.
- 60-74% (Satisfactory): Basic regression analysis with limited justification. Minimal diagnostics or feature engineering. Interpretation is mostly descriptive. Missing a few minor required analysis components.
- Below 60% (Weak): Overly simplistic analysis (e.g., single regression with little justification), missing key components such as controls, diagnostics, or meaningful interpretation.

## Part 3: Survival Analysis Design (15%)

### Task 1 - Propose an analytical question (5%)

Given this dataset, propose an analytical question can be answered using survival analysis. Write a short paragraph describing your proposed question and motivate it. Specifically, your description should cover who will benefit from the findings from this analytical question, why the benefit is practically important, and why this question is appropriate for survival analysis.

### Task 2 - Describe design of the survival analysis (5%)

Following your proposed question, describe how you would perform the survival analysis. Your question must clearly define the event of interested, how would you prepare the data, how will you handle the censoring, and at least one key predictor variable you would include in a survival (regression) model.

### Task 3 - Discuss limitations (5%)

After the description of your proposed analysis, write a short paragraph describing the main limitations of your analysis.

## Part 4: GenAI-Augmented Reanalysis (30%)

In this part, you will rebuild and improve your analyses from Part 2 (Regression) by using generative AI tools (e.g., ChatGPT, Claude) as a co-engineer. Following the below steps to complete this task:

- Lists representative prompts and explain how AI suggestions influenced your analysis.
- Clearly describe how your revised analysis differs from your original, from model specification, feature engineering, to model interpretation.
- Report if the regression modeling effectiveness has been improved and in what way. Note you need to specify how you define model effectiveness.
- Report if the original findings still hold.
- Report the limitations of your refined regression analysis.

## Bonus (+1 point)

Identify one non-trivial analytical mistake or limitation introduced by the AI tool and explain why it is problematic.
