"""Data cleaning script for the IBM HR Employee Attrition dataset (P6).

Reads the raw CSV from ``data/raw/`` without modifying it, performs quality
checks, removes constant and identifier columns, saves an analytical cleaned
dataset and a leak-free modeling dataset into ``data/cleaned/``, and writes
``data/cleaned/data_quality_log.csv``.
"""

from pathlib import Path
import pandas as pd


# Paths resolved relative to the project root so the script works from any directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
CLEANED_DIR = PROJECT_ROOT / "data" / "cleaned"
ANALYTICAL_OUTPUT_PATH = CLEANED_DIR / "hr_attrition_cleaned.csv"
MODELING_OUTPUT_PATH = CLEANED_DIR / "hr_attrition_modeling.csv"
QUALITY_LOG_PATH = CLEANED_DIR / "data_quality_log.csv"

# Columns removed for analysis and modeling, along with the reason for each.
COLUMNS_TO_DROP = {
    "EmployeeCount": "Constant column (every row equals 1; zero variance).",
    "StandardHours": "Constant column (every row equals 80; zero variance).",
    "Over18": "Constant column (every row equals 'Y'; zero variance).",
    "EmployeeNumber": "Unique employee identifier with no predictive or analytical feature value.",
}

# Nominal categorical columns encoded via fixed one-hot dummies (target-free).
NOMINAL_COLUMNS = [
    "Department",
    "EducationField",
    "Gender",
    "JobRole",
    "MaritalStatus",
]


def load_raw_data(raw_path: Path) -> pd.DataFrame:
    """Load the original raw CSV file in read-only fashion."""
    if not raw_path.exists():
        raise FileNotFoundError(f"Raw dataset not found at: {raw_path}")
    return pd.read_csv(raw_path)


def add_log(logs: list[dict], issue: str, rule_applied: str, rows_affected: int) -> None:
    """Append a structured entry to the data quality log."""
    logs.append(
        {
            "issue": issue,
            "rule_applied": rule_applied,
            "rows_affected": int(rows_affected),
        }
    )


def run_quality_checks(df: pd.DataFrame, logs: list[dict]) -> pd.DataFrame:
    """Inspect missing values, duplicates, text consistency, and value validity."""
    cleaned = df.copy()

    # 1. Missing values check
    total_missing = int(cleaned.isnull().sum().sum())
    add_log(
        logs,
        issue="Missing values check",
        rule_applied="Checked all 35 columns for null/NaN values; none imputed or dropped.",
        rows_affected=total_missing,
    )

    # 2. Exact duplicate rows check
    duplicate_rows = int(cleaned.duplicated().sum())
    if duplicate_rows > 0:
        cleaned = cleaned.drop_duplicates().reset_index(drop=True)
    add_log(
        logs,
        issue="Duplicate rows check",
        rule_applied="Checked full-row duplicates (drop_duplicates if > 0).",
        rows_affected=duplicate_rows,
    )

    # 3. Duplicate EmployeeNumber check (before dropping identifier)
    duplicate_ids = int(cleaned["EmployeeNumber"].duplicated().sum())
    add_log(
        logs,
        issue="Duplicate EmployeeNumber check",
        rule_applied="Verified EmployeeNumber uniqueness across all employee records.",
        rows_affected=duplicate_ids,
    )

    # 4. Whitespace and inconsistent text check on string columns
    text_columns = cleaned.select_dtypes(include=["object", "string"]).columns
    whitespace_cells = 0
    for col in text_columns:
        stripped = cleaned[col].str.strip()
        whitespace_cells += int((cleaned[col] != stripped).sum())
        cleaned[col] = stripped
    add_log(
        logs,
        issue="Inconsistent text / whitespace check",
        rule_applied="Stripped leading/trailing whitespace across all string columns.",
        rows_affected=whitespace_cells,
    )

    # 5. Numeric range and logical tenure consistency checks
    invalid_mask = (
        (cleaned["Age"] < 18)
        | (cleaned["MonthlyIncome"] <= 0)
        | (cleaned["DistanceFromHome"] < 1)
        | (cleaned["TotalWorkingYears"] < cleaned["YearsAtCompany"])
        | (cleaned["YearsAtCompany"] < cleaned["YearsInCurrentRole"])
        | (cleaned["YearsAtCompany"] < cleaned["YearsSinceLastPromotion"])
        | (cleaned["YearsAtCompany"] < cleaned["YearsWithCurrManager"])
    )
    invalid_rows = int(invalid_mask.sum())
    add_log(
        logs,
        issue="Invalid numeric or tenure consistency check",
        rule_applied=(
            "Verified Age >= 18, MonthlyIncome > 0, DistanceFromHome >= 1, "
            "and tenure hierarchy consistency; all employee records preserved."
        ),
        rows_affected=invalid_rows,
    )

    return cleaned


def drop_unnecessary_columns(df: pd.DataFrame, logs: list[dict]) -> pd.DataFrame:
    """Remove constant and identifier columns and record each removal."""
    reduced = df.copy()
    for col, reason in COLUMNS_TO_DROP.items():
        if col in reduced.columns:
            reduced = reduced.drop(columns=[col])
            add_log(
                logs,
                issue=f"Unnecessary column: {col}",
                rule_applied=f"Removed column '{col}'. {reason} Zero employee rows deleted.",
                rows_affected=len(reduced),
            )
    return reduced


def create_modeling_dataset(df_clean: pd.DataFrame, logs: list[dict]) -> pd.DataFrame:
    """Create a leak-free encoded dataset for machine learning modeling.

    All mappings here are deterministic and do not use target statistics or
    full-dataset distributions (numeric scaling is deferred to train/test split).
    """
    modeling = df_clean.copy()

    # Convert Attrition target to binary (Yes=1, No=0)
    attrition_map = {"Yes": 1, "No": 0}
    if not set(modeling["Attrition"].unique()).issubset(attrition_map.keys()):
        raise ValueError("Unexpected values found in Attrition column.")
    modeling["Attrition"] = modeling["Attrition"].map(attrition_map).astype(int)
    add_log(
        logs,
        issue="Target variable encoding (modeling dataset)",
        rule_applied="Mapped Attrition ('Yes' -> 1, 'No' -> 0) in separate modeling dataset.",
        rows_affected=len(modeling),
    )

    # Convert OverTime to binary (Yes=1, No=0)
    overtime_map = {"Yes": 1, "No": 0}
    if not set(modeling["OverTime"].unique()).issubset(overtime_map.keys()):
        raise ValueError("Unexpected values found in OverTime column.")
    modeling["OverTime"] = modeling["OverTime"].map(overtime_map).astype(int)

    # Convert BusinessTravel using its natural order (no target info used)
    travel_map = {"Non-Travel": 0, "Travel_Rarely": 1, "Travel_Frequently": 2}
    if not set(modeling["BusinessTravel"].unique()).issubset(travel_map.keys()):
        raise ValueError("Unexpected values found in BusinessTravel column.")
    modeling["BusinessTravel"] = modeling["BusinessTravel"].map(travel_map).astype(int)

    # One-hot encode nominal categorical features without target leakage
    modeling = pd.get_dummies(
        modeling,
        columns=NOMINAL_COLUMNS,
        drop_first=True,
        dtype=int,
    )
    add_log(
        logs,
        issue="Categorical feature encoding (modeling dataset)",
        rule_applied=(
            "Applied deterministic binary/ordinal mapping (OverTime, BusinessTravel) "
            "and one-hot encoding (drop_first=True) on nominal columns; "
            "numeric scaling deferred until after train-test split to avoid data leakage."
        ),
        rows_affected=len(modeling),
    )

    return modeling


def main() -> None:
    """Run the full data cleaning pipeline and export outputs."""
    CLEANED_DIR.mkdir(parents=True, exist_ok=True)
    quality_logs: list[dict] = []

    raw_df = load_raw_data(RAW_DATA_PATH)
    checked_df = run_quality_checks(raw_df, quality_logs)
    analytical_df = drop_unnecessary_columns(checked_df, quality_logs)
    modeling_df = create_modeling_dataset(analytical_df, quality_logs)

    # Export cleaned analytical dataset, modeling dataset, and quality log
    analytical_df.to_csv(ANALYTICAL_OUTPUT_PATH, index=False)
    modeling_df.to_csv(MODELING_OUTPUT_PATH, index=False)
    log_df = pd.DataFrame(quality_logs)
    log_df.to_csv(QUALITY_LOG_PATH, index=False)

    print(f"Raw shape:        {raw_df.shape}")
    print(f"Analytical shape: {analytical_df.shape}")
    print(f"Modeling shape:   {modeling_df.shape}")
    print(f"Saved analytical data to: {ANALYTICAL_OUTPUT_PATH}")
    print(f"Saved modeling data to:   {MODELING_OUTPUT_PATH}")
    print(f"Saved quality log to:     {QUALITY_LOG_PATH}")


if __name__ == "__main__":
    main()
