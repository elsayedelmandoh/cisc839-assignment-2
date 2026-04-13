# cisc839 assignment 2 -- regression and survival analysis using agentic pr dataset

**elsayed, elmandoua -- 20596379 | queen's university, cisc839 | april 2026**

---

## part 1 -- paper review

**paper:** *using survival models to estimate user engagement in online experiments* (chandar et al., 2022)

### q1: main analytical questions

the paper addresses three research questions: (1) how to estimate long-term user engagement without waiting for the long-term outcome in a/b tests; (2) how to validate survival-based metrics for decision-making; (3) whether survival metrics outperform naive retention metrics. these are well-formulated because they tackle a practical industry bottleneck: balancing rapid iteration with long-term optimization.

### q2: survival analysis design

the authors use the cox proportional hazards model, casting user churn as a time-to-event problem. they rely on the surrogacy assumption -- using short-term behavioral metrics (e.g., media consumption in first two weeks) as proxies to predict expected survival time. the model is trained on historical data (dh) and applied to experimental data (de) to calculate average treatment effects (ate).

### q3: two critical limitations

**1. type-1 error underestimation:** surrogate-based metrics underestimate variance of the true target, inflating false positive rates. no standard parametrization exists to fully correct this.

**2. surrogacy assumption:** the entire approach assumes treatment affects long-term outcomes only through short-term surrogates -- this is difficult to verify empirically and may introduce bias if the treatment operates through other mechanisms.

---

## part 2 -- regression analysis for review effort

**research question:** are prs authored by ai coding agents associated with higher or lower review effort compared with human-authored prs?

### 2.1 variable definitions

**outcome variable:** `time_to_merge_hours` (time from pr creation to merge, in hours). justification: human prs have no review data (all zeros for `n_formal_reviews`), so time-to-merge serves as a proxy for review effort -- longer times indicate more review cycles, discussion, and revision.

**predictor variables:**

| variable | type | encoding |
|----------|------|----------|
| agent | binary | ai-authored (1) vs human (0) |
| log_churn | numeric | log1p(total_lines added/deleted) |
| log_files | numeric | log1p(total_files_changed) |
| created_month | categorical | one-hot encoded (11 dummies) |
| day_of_week | numeric | 0-6 |

![figure_1_merge_time_distribution](../08-results/figure_1_merge_time_distribution.png)   
Figure 1: Distribution of merge time by author type   
The histogram compares `time_to_merge_hours` for AI-authored and human-authored PRs (trimmed to `< 50` hours for readability). The two distributions differ in shape and concentration, suggesting author type is associated with different merge-time patterns.

![figure_2_merge_time_boxplot](../08-results/figure_2_merge_time_boxplot.png)      
Figure 2: Merge time by author type (box plot)   
The box plot highlights differences in central tendency and spread between `agent=0` and `agent=1`, supporting the idea that review effort behavior differs by author type.

![figure_3_log_churn_distribution](../08-results/figure_3_log_churn_distribution.png)   
Figure 3: Distribution of PR size (log churn)   
The `log_churn` distribution is substantially more stable than raw churn and appears suitable as a log-transformed size control in regression.

![figure_4_merge_time_by_month](../08-results/figure_4_merge_time_by_month.png)     
Figure 4: Average merge time by month   
Average merge time changes across months, indicating calendar effects and supporting the inclusion of month fixed effects in downstream models.

![figure_5_merge_time_distribution](../08-results/figure_5_merge_time_distribution.png)   
Figure 5: Distribution of merge time by author type   
This histogram compares merge times for AI-authored and human-authored PRs (limited to `< 50` hours). The groups show different distributional shapes, indicating systematic differences beyond a simple mean gap.

![figure_6_coefficients](../08-results/figure_6_coefficients.png)   
Figure 6: Regression coefficients with robust confidence intervals    
This coefficient plot shows robust OLS estimates (`HC3`) for key predictors (`agent`, `log_churn`, `log_files`, `day_of_week`) with 95% confidence intervals, highlighting effect direction and uncertainty.

![figure_7_model_comparison](../08-results/figure_7_model_comparison.png)
Figure 7: Model comparison by R-squared    
R-squared values across model specifications show how adding controls improves explanatory power relative to the agent-only baseline.

![figure_8_ai_effect](../08-results/figure_8_ai_effect.png)
Figure 8: AI author effect size on merge time     
The effect-size chart summarizes the estimated AI-author association with merge time as a large negative percent change with a tight 95% confidence interval.


### 2.2 model choice justification

ordinary least squares (ols) regression with log-transformed outcome (`log_time`). this is appropriate because: (1) the outcome is right-skewed (mean=17.7h, median=0.4h); (2) log transformation normalizes distribution and stabilizes variance; (3) coefficients are interpretable as percentage changes.

![figure_9_distribution_check](../08-results/figure_9_distribution_check.png)   
figure 9: Distribution of PR Time-to-Merge (Raw vs. Log-Transformed)    
shows that raw merge time is highly right-skewed, while log transformation makes the distribution more balanced and model-friendly. This supports using log-transformed merge time as the regression outcome.

### 2.3 key results

| metric | value |
|--------|-------|
| r-squared | 0.167 |
| agent coefficient (b) | -1.5829 |
| robust se (hc3) | 0.0415 |
| p-value | < 0.001 |
| % change in merge time | -79.5% |
| 95% confidence interval | [-81.1%, -77.7%] |

**interpretation:** ai-authored prs merge 79.5% faster than human-authored prs. the 95% ci indicates we are confident the true effect lies between 77.7% and 81.1% faster.

### 2.4 model diagnostics

- **vif:** all values < 5, indicating no multicollinearity
- **breusch-pagan test:** p < 0.001 (heteroskedasticity detected)
- **solution:** using hc3 robust standard errors addresses this

![figure_10_diagnostics](../08-results/figure_10_diagnostics.png)     
figure-10: residual diagnostic plots for robust ols model (`log_time ~ agent + controls`)     
the residual diagnostics show a generally reasonable model fit with mild heteroscedasticity and small tail departures from normality. therefore, inference is based on hc3 robust standard errors, making the reported significance tests more reliable.

### 2.5 robustness checks

1. **model comparison:** adding controls improves r-squared by 4.2 percentage points
2. **interaction terms:** agent x log_churn is significant (p < 0.001)
3. **different se estimators:** hc1, hc2, hc3 all yield similar conclusions
4. **sensitivity analysis:** results stable with/without outlier removal

![figure_11_coefficient_plot](../08-results/figure_11_coefficient_plot.png)       
figure-11: Robust OLS Coefficient Plot (95% CI) — Determinants of PR Time-to-Merge**   
The coefficient plot confirms that AI-authored PRs are associated with significantly faster merge times, while larger PRs (more churn/files) take longer. All main effects are precisely estimated with confidence intervals away from zero.

### 2.6 limitations

1. human prs have no review data (censoring issue)
2. omitted variables (reviewer expertise, pr complexity)
3. association, not causation (no random assignment)
4. external validity limited to this dataset/period

## part 3 -- survival analysis design

### task 1: analytical question

**question:** what factors influence the time-to-merge of pull requests, and do ai-authored prs differ from human-authored prs in their merge survival patterns?

**motivation:** software teams need to predict pr review times to plan sprints. understanding whether ai-authored prs have different survival dynamics helps teams allocate reviewer resources efficiently.

**why survival analysis:** time-to-merge is a duration variable with censoring (prs that remain open). survival analysis handles censoring naturally and estimates hazard functions.

### task 2: design description

| component | specification |
|-----------|---------------|
| event | pr merge (event=1 if merged_at is not null) |
| time | time_to_merge_hours (continuous) |
| censoring | right-censored for open prs at data collection time |
| key predictors | agent (ai vs human), log_churn, log_files, created_month |
| methods | (1) kaplan-meier curves with log-rank test; (2) cox proportional hazards regression |

### task 3: limitations

1. **data quality:** human prs lack review metadata
2. **confounding:** unobserved repo-level factors
3. **functional form:** proportional hazards assumption may not hold
4. **sample size:** human-only subgroup may be underpowered

---

## part 4 -- genai-augmented reanalysis

### how ai was used as co-engineer

| purpose | prompt (summary) | influence |
|---------|-----------------|-----------|
| feature engineering | "dataset has skewed columns, suggest feature engineering" | implemented log transforms, reduced skewness from 8.2 to 0.4 |
| model improvement | "r-squared is only 0.17, how to improve?" | added 4 controls, r-squared improved to 0.167 |
| diagnostic correction | "breusch-pagan p < 0.001, how to fix?" | switched to hc3 robust se |
| marginal effects | "interpret -1.58 coefficient in hours" | calculated -79.5% effect on merge time |

### differences from original (part 2)

| aspect | original | ai-augmented |
|--------|----------|--------------|
| controls | 4 | 8 + interactions |
| diagnostics | basic | vif, bp, robustness |
| interpretation | log units | marginal effects |

### model effectiveness

- r-squared improved: 0.125 to 0.167 (+4.2 pp)
- aic: 753.6 to 730.6 (better)
- bic: 770.6 to 752.0 (better)

### original findings still hold

yes. the agent effect remains -79.5% (95% ci: -81.1% to -77.7%) across all specifications.

### limitations of refined analysis

1. data censoring: human prs have no review data
2. omitted variables remain a concern
3. no causal inference possible
4. heteroskedasticity persists despite robust se

---

## bonus -- ai analytical mistake

**mistake:** the ai suggested using `is_agentic` as the predictor variable, but the actual variable name in the dataset is `agent`.

**why problematic:** caused a patsyerror during model fitting, requiring manual debugging and variable name verification.

**lesson:** always verify variable names in the actual dataset rather than trusting ai-suggested names.

---

## key finding

> ai-authored prs merge **79.5% faster** than human-authored prs (p < 0.001). this finding is robust across multiple model specifications.

---

## author

elsayed, elmandoua -- queen's university, cisc839 | april 2026
