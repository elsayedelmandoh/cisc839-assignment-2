"""Project-wide helpers functions"""

import numpy as np
import pandas as pd
from src.config.settings import HF_ROOT, OUTLIER_PERCENTILE


def load_data() -> dict[str, pd.DataFrame]:
    """Load AIDev-pop tables from HuggingFace and return as a dict."""
    tables = {
        "pr": f"{HF_ROOT}/pull_request.parquet",
        "human_pr": f"{HF_ROOT}/human_pull_request.parquet",
        "pr_reviews": f"{HF_ROOT}/pr_reviews.parquet",
        "pr_review_comments": f"{HF_ROOT}/pr_review_comments_v2.parquet",  # filename is _v2 on HF
        "pr_commit_details": f"{HF_ROOT}/pr_commit_details.parquet",
        "pr_task_type": f"{HF_ROOT}/pr_task_type.parquet",
        "human_pr_task_type": f"{HF_ROOT}/human_pr_task_type.parquet",
    }
    data = {name: pd.read_parquet(path) for name, path in tables.items()}
    for name, df in data.items():
        print(f"  {name:25s} {len(df):>10,} rows")
    return data


def prepare_analysis_df(data: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Combine agentic + human PRs, filter merged, compute metrics,
    remove top-percentile outliers by code churn.

    Returns the analysis-ready dataframe.
    """
    pr_df = data["pr"].copy()
    human_pr_df = data["human_pr"].copy()

    human_pr_df["agent"] = "Human"
    human_pr_df["is_agentic"] = False
    pr_df["is_agentic"] = True

    all_prs = pd.concat([pr_df, human_pr_df], ignore_index=True)
    all_prs = all_prs[all_prs["merged_at"].notna()].copy()
    all_prs["created_at"] = pd.to_datetime(all_prs["created_at"])
    all_prs["merged_at"] = pd.to_datetime(all_prs["merged_at"])

    # ── Metric 1: formal review count per PR (from pr_reviews; agentic only) ──
    # Note: pr_reviews only covers agentic PRs; human PR review data is absent
    # from this dataset.  We set n_formal_reviews=NaN for human PRs and expose
    # has_review_data so downstream notebooks can filter appropriately.
    rev_df = data["pr_reviews"]
    formal_review_counts = rev_df.groupby("pr_id").size().rename("n_formal_reviews")
    all_prs = all_prs.merge(
        formal_review_counts,
        left_on="id",
        right_index=True,
        how="left",
    )
    all_prs["has_review_data"] = all_prs["n_formal_reviews"].notna()
    all_prs["n_formal_reviews"] = all_prs["n_formal_reviews"].fillna(0).astype(int)

    # ── Metric 1b: inline review-comment count per PR (agentic only) ──
    rc_df = data["pr_review_comments"]
    if "pr_id" in rc_df.columns:
        rc_pr_id = rc_df["pr_id"]
    else:
        rc_with_pr = rc_df.merge(
            rev_df[["id", "pr_id"]],
            left_on="pull_request_review_id",
            right_on="id",
            suffixes=("", "_review"),
        )
        rc_pr_id = rc_with_pr["pr_id"]

    review_comment_counts = rc_pr_id.value_counts().rename("n_review_comments")
    all_prs = all_prs.merge(
        review_comment_counts,
        left_on="id",
        right_index=True,
        how="left",
    )
    all_prs["n_review_comments"] = all_prs["n_review_comments"].fillna(0).astype(int)

    # ── Metric 2: time-to-merge (hours) ──
    all_prs["time_to_merge_hours"] = (
        all_prs["merged_at"] - all_prs["created_at"]
    ).dt.total_seconds() / 3600

    churn = (
        data["pr_commit_details"]
        .groupby("pr_id")
        .agg(
            total_additions=("additions", "sum"),
            total_deletions=("deletions", "sum"),
            total_files_changed=("filename", "nunique"),
        )
    )
    churn["total_churn"] = churn["total_additions"] + churn["total_deletions"]
    all_prs = all_prs.merge(churn, left_on="id", right_index=True, how="left")
    all_prs["total_churn"] = all_prs["total_churn"].fillna(0)

    threshold = all_prs["total_churn"].quantile(OUTLIER_PERCENTILE / 100)
    before = len(all_prs)
    all_prs = all_prs[all_prs["total_churn"] <= threshold].copy()
    print(f"\n  Churn threshold (p{OUTLIER_PERCENTILE}): {threshold:,.0f} lines")
    print(f"  Outliers removed: {before - len(all_prs):,}")
    print(f"  Final PR count:   {len(all_prs):,}")

    return all_prs


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add engineered features for regression analysis.

    performs:
    - log transformations for skewed variables
    - temporal feature extraction
    - binary indicator encoding

    returns a new dataframe with added columns.
    """
    df = df.copy()

    # primary predictor: binary indicator
    df["agent"] = df["is_agentic"].astype(int)

    # log-transform positive.skewed outcome and predictors
    df["log_time"] = np.log1p(df["time_to_merge_hours"])
    df["log_churn"] = np.log1p(df["total_churn"].fillna(0))
    df["log_files"] = np.log1p(df["total_files_changed"].fillna(0))

    # temporal controls
    df["created_month"] = df["created_at"].dt.month
    df["day_of_week"] = df["created_at"].dt.dayofweek
    df["created_year"] = df["created_at"].dt.year

    # hour of day (cyclical encoding potential)
    df["created_hour"] = df["created_at"].dt.hour

    # is weekend flag
    df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)

    return df
