# Task 3 - Discuss limitations (5%)

## Limitations of the Survival Analysis Design

1. **Data limitation**: Human-authored PRs have no review data (all have n_formal_reviews = 0)
   - This means the analysis can only be conducted on AI-authored PRs
   - Cannot compare AI vs human PRs for time-to-first-review

2. **Selection bias**: Only PRs that were successfully merged are in the dataset
   - Rejected or abandoned PRs are not included
   - This may overrepresent "successful" PRs

3. **Interval censoring**: Exact review times may not be captured
   - We only know if a review occurred, not the exact timestamp
   - Uses time_to_merge as proxy for observation time

4. **Omitted variables**: Important confounders not available:
   - Reviewer experience and availability
   - Repository activity level at time of submission
   - PR quality metrics (code smells, test coverage)
   - Author reputation/history

5. **Proportional hazards assumption**: May not hold for all covariates
   - Need to test and potentially use time-varying hazards if violated

6. **External validity**: Results may not generalize to other datasets
   - AI coding agents are a new phenomenon
   - Repository types and reviewer behaviors vary widely