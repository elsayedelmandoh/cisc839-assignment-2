# Task 2 - Describe design of the survival analysis (5%)

## Study Design

### Event Definition
- **Event of interest**: First formal review received (n_formal_reviews >= 1)
- **Time variable**: Time from PR creation to first review (in hours)

### Data Preparation
1. Create binary indicator: `received_review = 1 if n_formal_reviews >= 1, else 0`
2. For PRs with reviews: `time_to_first_review` = time from creation to first review
3. For PRs without reviews: `time_to_first_review` = observation time (time_to_merge_hours or last observed time), with `received_review = 0` (censored)

### Censoring
- **Right-censoring**: PRs that did not receive any formal review during the observation period
- These PRs have `received_review = 0` with their observation time as the censoring time
- This is administratively censored data (observation ends at data collection time)

### Key Predictor Variables
1. **is_agentic**: Primary predictor - AI vs human authored PR
2. **total_churn**: PR size (additions + deletions)
3. **total_files_changed**: Number of files changed (complexity proxy)
4. **hour_of_day**: When PR was created (business hours vs off-hours)
5. **day_of_week**: Day of week (weekday vs weekend)

### Statistical Methods
1. **Kaplan-Meier curves**: Estimate survival functions, compare via log-rank test
2. **Cox proportional hazards**: Model hazard of receiving a review as function of covariates
   - Hazard ratio interpretation: HR > 1 means faster time to review
   - Test proportional hazards assumption

### Expected Output
- Kaplan-Meier plot showing time-to-first-review curves by agentic status
- Log-rank test p-value
- Cox model coefficients with 95% confidence intervals
- Hazard ratios for each predictor