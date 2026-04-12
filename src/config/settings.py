"""Project-wide constants and configuration."""

# HuggingFace dataset
HF_ROOT = "hf://datasets/hao-li/AIDev"

# Filtering thresholds
OUTLIER_PERCENTILE = 95  # remove top-5 % PRs by code churn

# analysis constants
OUTCOME_VAR = "time_to_merge_hours"
OUTCOME_VAR_LOG = "log_time"
PRIMARY_PREDICTOR = "is_agentic"
PRIMARY_PREDICTOR_INT = "agent"

# control variables for regression
CONTROL_VARS = ["log_churn", "log_files", "created_month", "day_of_week"]

# significance thresholds
ALPHA = 0.05
P_VALUE_THRESHOLD = 0.001
