# Task 1 - Propose an analytical question (5%)

## Analytical Question

**What factors affect the time it takes for a pull request to receive its first formal review?**

## Motivation

Understanding what influences the time to first review is critical for both:
- **Project maintainers**: To identify bottlenecks in the review process and allocate reviewer resources effectively
- **PR authors**: To know which PR characteristics lead to faster reviews, helping them submit higher-quality PRs

This question is practically important because faster reviews improve developer productivity and reduce cycle time in software projects.

## Why Survival Analysis is Appropriate

1. **Time-to-event data**: The outcome is time (in hours) from PR creation to first review
2. **Censoring**: Many PRs may never receive a review during the observation period - these are right-censored observations
3. **Covariates**: We can model how PR characteristics (size, complexity, author type) affect the hazard of receiving a review

Survival analysis is the standard method for analyzing time-to-event data with censoring, making it the appropriate choice for this question.