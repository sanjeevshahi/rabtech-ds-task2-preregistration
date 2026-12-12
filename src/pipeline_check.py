import os
import json
import numpy as np
import pandas as pd
from scipy import stats

def generate_synthetic_data(n: int = 200, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    return pd.DataFrame({
        "student_id": range(1, n + 1),
        "test_prep": rng.choice(["completed", "none"], size=n),
        "parental_education": rng.choice(
            ["high school", "bachelor's degree", "master's degree"], size=n
        ),
        "math_score": rng.uniform(40, 100, size=n).round(1),
        "reading_score": rng.uniform(40, 100, size=n).round(1),
        "writing_score": rng.uniform(40, 100, size=n).round(1),
    })

def run_cleaning_and_transform(df: pd.DataFrame) -> pd.DataFrame:
    df_clean = df.dropna(subset=["test_prep", "math_score", "reading_score", "writing_score"]).copy()
    for col in ["math_score", "reading_score", "writing_score"]:
        df_clean = df_clean[(df_clean[col] >= 0) & (df_clean[col] <= 100)]
    df_clean = df_clean.drop_duplicates()

    df_clean["composite_score"] = (
        df_clean[["math_score", "reading_score", "writing_score"]].mean(axis=1).round(2)
    )
    df_clean["test_prep_binary"] = (df_clean["test_prep"] == "completed").astype(int)
    return df_clean

def verify_output_contract(df_processed: pd.DataFrame) -> dict:
    group_comp = df_processed[df_processed["test_prep_binary"] == 1]["composite_score"]
    group_none = df_processed[df_processed["test_prep_binary"] == 0]["composite_score"]

    t_stat, p_val = stats.ttest_ind(group_comp, group_none, equal_var=False)
    pooled_sd = np.sqrt((group_comp.var(ddof=1) + group_none.var(ddof=1)) / 2)
    cohens_d = (group_comp.mean() - group_none.mean()) / pooled_sd

    contract = {
        "status": "PASSED",
        "rows_processed": int(len(df_processed)),
        "required_columns_present": all(
            c in df_processed.columns for c in ["composite_score", "test_prep_binary"]
        ),
        "null_count_after_cleaning": int(df_processed.isna().sum().sum()),
        "synthetic_t_stat": round(float(t_stat), 4),
        "synthetic_p_value": round(float(p_val), 4),
        "synthetic_cohens_d": round(float(cohens_d), 4),
    }

    assert contract["required_columns_present"], "Missing derived columns!"
    assert contract["null_count_after_cleaning"] == 0, "Null values remain after cleaning!"
    assert not np.isnan(contract["synthetic_p_value"]), "Test returned NaN!"
    return contract

if __name__ == "__main__":
    os.makedirs("data/interim", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)

    synthetic_raw = generate_synthetic_data()
    synthetic_raw.to_csv("data/interim/synthetic_fixture.csv", index=False)

    processed_df = run_cleaning_and_transform(synthetic_raw)
    processed_df.to_csv("data/processed/synthetic_processed.csv", index=False)

    contract_report = verify_output_contract(processed_df)
    with open("reports/synthetic_contract_output.json", "w") as f:
        json.dump(contract_report, f, indent=4)

    print("Synthetic Pipeline Check Successful:")
    print(json.dumps(contract_report, indent=4))
