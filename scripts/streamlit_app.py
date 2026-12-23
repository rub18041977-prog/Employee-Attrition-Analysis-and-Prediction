"""Interactive Streamlit dashboard for Employee Attrition Analysis and Prediction (P11).

Run locally from the project root with:
    streamlit run scripts/streamlit_app.py
"""

import json
from pathlib import Path

import altair as alt
import joblib
import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CLEANED_DATA_PATH = PROJECT_ROOT / "data" / "cleaned" / "hr_attrition_cleaned.csv"
MODELING_DATA_PATH = PROJECT_ROOT / "data" / "cleaned" / "hr_attrition_modeling.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "best_attrition_model.pkl"
METRICS_PATH = PROJECT_ROOT / "reports" / "best_model_metrics.json"

AGE_BINS = [17, 25, 35, 45, 55, 100]
AGE_LABELS = ["18-25", "26-35", "36-45", "46-55", "56+"]

# Top 5 statistical drivers verified in P9 (Chi-Square Cramér's V)
TOP_P9_FACTORS = pd.DataFrame(
    [
        {"Rank": 1, "Factor": "OverTime", "Test": "Chi-Square", "Effect Size (V)": 0.2441, "p-value": "8.16e-21"},
        {"Rank": 2, "Factor": "JobRole", "Test": "Chi-Square", "Effect Size (V)": 0.2421, "p-value": "2.75e-15"},
        {"Rank": 3, "Factor": "JobLevel", "Test": "Chi-Square", "Effect Size (V)": 0.2221, "p-value": "6.63e-15"},
        {"Rank": 4, "Factor": "StockOptionLevel", "Test": "Chi-Square", "Effect Size (V)": 0.2030, "p-value": "4.38e-13"},
        {"Rank": 5, "Factor": "MaritalStatus", "Test": "Chi-Square", "Effect Size (V)": 0.1772, "p-value": "9.46e-11"},
    ]
)


st.set_page_config(
    page_title="Employee Attrition Analysis and Prediction",
    page_icon=":material/analytics:",
    layout="wide",
)


@st.cache_data(ttl="1h")
def load_cleaned_data() -> pd.DataFrame:
    """Load the cleaned analytical dataset and attach helper columns."""
    df = pd.read_csv(CLEANED_DATA_PATH)
    df["Attrition_Flag"] = (df["Attrition"] == "Yes").astype(int)
    df["AgeGroup"] = pd.cut(df["Age"], bins=AGE_BINS, labels=AGE_LABELS).astype(str)
    return df


@st.cache_data(ttl="1h")
def load_modeling_schema() -> tuple[list[str], dict[str, float]]:
    """Load exact modeling feature order and median defaults for background fields."""
    mod_df = pd.read_csv(MODELING_DATA_PATH)
    feature_cols = [c for c in mod_df.columns if c != "Attrition"]
    medians = {c: float(mod_df[c].median()) for c in feature_cols}
    return feature_cols, medians


@st.cache_resource
def load_trained_model():
    """Load the best serialized scikit-learn pipeline from P10."""
    return joblib.load(MODEL_PATH)


@st.cache_data(ttl="1h")
def load_best_metrics() -> dict:
    """Load the saved P10 evaluation metrics JSON."""
    return json.loads(METRICS_PATH.read_text(encoding="utf-8"))


def compute_grouped_rates(frame: pd.DataFrame, group_col: str) -> pd.DataFrame:
    """Compute headcount, attrition count, and attrition rate (%) for a column."""
    grouped = (
        frame.groupby(group_col, observed=False)["Attrition_Flag"]
        .agg(total_employees="count", attrition_count="sum")
        .reset_index()
    )
    grouped["attrition_rate_pct"] = (
        100.0 * grouped["attrition_count"] / grouped["total_employees"]
    ).round(2)
    return grouped


def build_model_input(
    user_inputs: dict,
    feature_cols: list[str],
    medians: dict[str, float],
) -> pd.DataFrame:
    """Encode user form inputs into the exact 43-column schema expected by the model."""
    row: dict[str, float | int] = {col: 0 for col in feature_cols}

    # Populate numeric features from medians first, then overwrite with user values
    for col in feature_cols:
        if "_" not in col:
            row[col] = medians[col]

    numeric_fields = [
        "Age",
        "DistanceFromHome",
        "EnvironmentSatisfaction",
        "JobLevel",
        "JobSatisfaction",
        "MonthlyIncome",
        "StockOptionLevel",
        "TotalWorkingYears",
        "WorkLifeBalance",
        "YearsAtCompany",
        "YearsInCurrentRole",
        "YearsSinceLastPromotion",
        "YearsWithCurrManager",
    ]
    for field in numeric_fields:
        row[field] = int(user_inputs[field])

    # Deterministic binary and ordinal encodings matching scripts/clean_data.py
    row["OverTime"] = 1 if user_inputs["OverTime"] == "Yes" else 0
    travel_map = {"Non-Travel": 0, "Travel_Rarely": 1, "Travel_Frequently": 2}
    row["BusinessTravel"] = travel_map[user_inputs["BusinessTravel"]]

    # One-hot encoded columns (drop_first=True reference categories stay 0)
    one_hot_selections = {
        f"Department_{user_inputs['Department']}": 1,
        f"EducationField_{user_inputs['EducationField']}": 1,
        f"Gender_{user_inputs['Gender']}": 1,
        f"JobRole_{user_inputs['JobRole']}": 1,
        f"MaritalStatus_{user_inputs['MaritalStatus']}": 1,
    }
    for dummy_col, val in one_hot_selections.items():
        if dummy_col in row:
            row[dummy_col] = val

    return pd.DataFrame([row], columns=feature_cols)


# --- Load Data and Artifacts ---
df = load_cleaned_data()
feature_cols, feature_medians = load_modeling_schema()
model = load_trained_model()
best_metrics = load_best_metrics()

# --- Header ---
st.title("Employee Attrition Analysis and Prediction")
st.caption("Data source: IBM HR Analytics Employee Attrition & Performance dataset (Kaggle).")

# --- Sidebar Filters ---
with st.sidebar:
    st.header("Filters")
    dept_options = sorted(df["Department"].unique().tolist())
    role_options = sorted(df["JobRole"].unique().tolist())
    gender_options = sorted(df["Gender"].unique().tolist())
    overtime_options = sorted(df["OverTime"].unique().tolist())

    selected_depts = st.multiselect(
        "Department", dept_options, default=dept_options, key="filter_department"
    )
    selected_roles = st.multiselect(
        "Job Role", role_options, default=role_options, key="filter_job_role"
    )
    selected_genders = st.multiselect(
        "Gender", gender_options, default=gender_options, key="filter_gender"
    )
    selected_overtime = st.multiselect(
        "OverTime", overtime_options, default=overtime_options, key="filter_overtime"
    )
    selected_ages = st.multiselect(
        "Age Group", AGE_LABELS, default=AGE_LABELS, key="filter_age_group"
    )

filtered_df = df[
    df["Department"].isin(selected_depts)
    & df["JobRole"].isin(selected_roles)
    & df["Gender"].isin(selected_genders)
    & df["OverTime"].isin(selected_overtime)
    & df["AgeGroup"].isin(selected_ages)
]

with st.sidebar:
    st.divider()
    st.write(f"Showing **{len(filtered_df):,}** of **{len(df):,}** employees")

if filtered_df.empty:
    st.warning("No employees match the selected filters. Adjust one or more sidebar filters.")
    st.stop()

# --- KPI Cards ---
total_emp = len(filtered_df)
left_emp = int(filtered_df["Attrition_Flag"].sum())
retained_emp = total_emp - left_emp
attrition_rate = 100.0 * left_emp / total_emp

with st.container(horizontal=True):
    st.metric("Total Employees", f"{total_emp:,}", border=True)
    st.metric("Employees Who Left", f"{left_emp:,}", border=True)
    st.metric("Employees Retained", f"{retained_emp:,}", border=True)
    st.metric("Attrition Rate", f"{attrition_rate:.2f}%", border=True)

# --- Interactive Charts (2x2 Grid) ---
st.subheader("Exploratory Attrition Breakdown")
row1_col1, row1_col2 = st.columns(2)
row2_col1, row2_col2 = st.columns(2)

with row1_col1:
    with st.container(border=True):
        st.markdown("**Attrition Distribution**")
        dist_df = (
            filtered_df["Attrition"]
            .value_counts()
            .reindex(["No", "Yes"], fill_value=0)
            .rename_axis("Attrition")
            .reset_index(name="Count")
        )
        dist_chart = (
            alt.Chart(dist_df)
            .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
            .encode(
                x=alt.X("Attrition:N", title="Attrition Status", sort=["No", "Yes"]),
                y=alt.Y("Count:Q", title="Employees"),
                color=alt.Color(
                    "Attrition:N",
                    scale=alt.Scale(domain=["No", "Yes"], range=["#4C72B0", "#DD8452"]),
                    legend=None,
                ),
                tooltip=["Attrition", "Count"],
            )
            .properties(height=270)
        )
        st.altair_chart(dist_chart, width="stretch")

with row1_col2:
    with st.container(border=True):
        st.markdown("**Attrition Rate by Department (%)**")
        dept_df = compute_grouped_rates(filtered_df, "Department").sort_values(
            "attrition_rate_pct", ascending=False
        )
        dept_chart = (
            alt.Chart(dept_df)
            .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4, color="#C44E52")
            .encode(
                x=alt.X("Department:N", title="Department", sort="-y"),
                y=alt.Y("attrition_rate_pct:Q", title="Attrition Rate (%)"),
                tooltip=[
                    alt.Tooltip("Department:N", title="Department"),
                    alt.Tooltip("total_employees:Q", title="Employees"),
                    alt.Tooltip("attrition_count:Q", title="Left"),
                    alt.Tooltip("attrition_rate_pct:Q", title="Attrition Rate (%)", format=".2f"),
                ],
            )
            .properties(height=270)
        )
        st.altair_chart(dept_chart, width="stretch")

with row2_col1:
    with st.container(border=True):
        st.markdown("**Attrition Rate by Job Role (%)**")
        role_df = compute_grouped_rates(filtered_df, "JobRole").sort_values(
            "attrition_rate_pct", ascending=False
        )
        role_chart = (
            alt.Chart(role_df)
            .mark_bar(cornerRadiusTopRight=4, cornerRadiusBottomRight=4, color="#4C72B0")
            .encode(
                y=alt.Y("JobRole:N", title="Job Role", sort="-x"),
                x=alt.X("attrition_rate_pct:Q", title="Attrition Rate (%)"),
                tooltip=[
                    alt.Tooltip("JobRole:N", title="Job Role"),
                    alt.Tooltip("total_employees:Q", title="Employees"),
                    alt.Tooltip("attrition_count:Q", title="Left"),
                    alt.Tooltip("attrition_rate_pct:Q", title="Attrition Rate (%)", format=".2f"),
                ],
            )
            .properties(height=290)
        )
        st.altair_chart(role_chart, width="stretch")

with row2_col2:
    with st.container(border=True):
        st.markdown("**Attrition Rate by OverTime (%)**")
        ot_df = compute_grouped_rates(filtered_df, "OverTime").sort_values(
            "attrition_rate_pct", ascending=False
        )
        ot_chart = (
            alt.Chart(ot_df)
            .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
            .encode(
                x=alt.X("OverTime:N", title="Works OverTime", sort=["Yes", "No"]),
                y=alt.Y("attrition_rate_pct:Q", title="Attrition Rate (%)"),
                color=alt.Color(
                    "OverTime:N",
                    scale=alt.Scale(domain=["Yes", "No"], range=["#C44E52", "#4C72B0"]),
                    legend=None,
                ),
                tooltip=[
                    alt.Tooltip("OverTime:N", title="OverTime"),
                    alt.Tooltip("total_employees:Q", title="Employees"),
                    alt.Tooltip("attrition_count:Q", title="Left"),
                    alt.Tooltip("attrition_rate_pct:Q", title="Attrition Rate (%)", format=".2f"),
                ],
            )
            .properties(height=290)
        )
        st.altair_chart(ot_chart, width="stretch")

# --- P9 Statistical Drivers & P10 Model Summary ---
st.subheader("Key Drivers (P9) & Best Model Performance (P10)")
info_col1, info_col2 = st.columns(2)

with info_col1:
    with st.container(border=True):
        st.markdown("**Top 5 Attrition Factors (P9 Chi-Square Ranking)**")
        st.dataframe(TOP_P9_FACTORS, hide_index=True, width="stretch")
        st.caption(
            "Top numerical drivers (t-test): TotalWorkingYears, YearsInCurrentRole, "
            "MonthlyIncome, and Age."
        )

with info_col2:
    with st.container(border=True):
        st.markdown(f"**Best Model:** `{best_metrics['best_model_name']}`")
        st.caption(
            f"Strategy: {best_metrics['imbalance_strategy']} | "
            f"Test set: {best_metrics['test_samples']} employees "
            f"({best_metrics['test_attrition_cases']} attrition cases)"
        )
        with st.container(horizontal=True):
            st.metric("Precision", f"{best_metrics['precision']:.2%}", border=True)
            st.metric("Recall", f"{best_metrics['recall']:.2%}", border=True)
            st.metric("F1-Score", f"{best_metrics['f1_score']:.2%}", border=True)
            st.metric("ROC-AUC", f"{best_metrics['roc_auc']:.2%}", border=True)

# --- Employee Attrition Prediction Form ---
st.subheader("Employee Attrition Risk Estimator")
st.info(
    "Educational estimate only: Predictions come from a course model trained on historical "
    "Kaggle benchmark data and must not be used for actual HR or employment decisions."
)

with st.form("attrition_prediction_form"):
    p_col1, p_col2, p_col3 = st.columns(3)

    with p_col1:
        in_age = st.slider("Age", min_value=18, max_value=60, value=32, key="pred_age")
        in_gender = st.selectbox("Gender", sorted(df["Gender"].unique()), key="pred_gender")
        in_marital = st.selectbox(
            "Marital Status", sorted(df["MaritalStatus"].unique()), key="pred_marital"
        )
        in_dept = st.selectbox(
            "Department", sorted(df["Department"].unique()), key="pred_dept"
        )
        in_role = st.selectbox(
            "Job Role", sorted(df["JobRole"].unique()), key="pred_role"
        )
        in_edu_field = st.selectbox(
            "Education Field", sorted(df["EducationField"].unique()), key="pred_edufield"
        )

    with p_col2:
        in_income = st.number_input(
            "Monthly Income ($)", min_value=1000, max_value=20000, value=4500, step=250, key="pred_income"
        )
        in_job_level = st.selectbox("Job Level (1-5)", [1, 2, 3, 4, 5], index=0, key="pred_level")
        in_overtime = st.selectbox("Works OverTime", ["Yes", "No"], index=0, key="pred_overtime")
        in_travel = st.selectbox(
            "Business Travel",
            ["Non-Travel", "Travel_Rarely", "Travel_Frequently"],
            index=1,
            key="pred_travel",
        )
        in_stock = st.selectbox("Stock Option Level (0-3)", [0, 1, 2, 3], index=0, key="pred_stock")
        in_distance = st.slider("Distance From Home", min_value=1, max_value=29, value=10, key="pred_dist")

    with p_col3:
        in_total_years = st.slider("Total Working Years", min_value=0, max_value=40, value=6, key="pred_tot_yrs")
        in_company_years = st.slider("Years at Company", min_value=0, max_value=40, value=3, key="pred_comp_yrs")
        in_role_years = st.slider("Years in Current Role", min_value=0, max_value=18, value=2, key="pred_role_yrs")
        in_mgr_years = st.slider("Years With Current Manager", min_value=0, max_value=17, value=2, key="pred_mgr_yrs")
        in_promo_years = st.slider("Years Since Last Promotion", min_value=0, max_value=15, value=1, key="pred_promo_yrs")
        in_job_sat = st.selectbox("Job Satisfaction (1-4)", [1, 2, 3, 4], index=1, key="pred_jobsat")
        in_env_sat = st.selectbox("Environment Satisfaction (1-4)", [1, 2, 3, 4], index=1, key="pred_envsat")
        in_wlb = st.selectbox("Work-Life Balance (1-4)", [1, 2, 3, 4], index=2, key="pred_wlb")

    submitted = st.form_submit_button("Predict Attrition Risk", type="primary")

if submitted:
    user_payload = {
        "Age": in_age,
        "Gender": in_gender,
        "MaritalStatus": in_marital,
        "Department": in_dept,
        "JobRole": in_role,
        "EducationField": in_edu_field,
        "MonthlyIncome": in_income,
        "JobLevel": in_job_level,
        "OverTime": in_overtime,
        "BusinessTravel": in_travel,
        "StockOptionLevel": in_stock,
        "DistanceFromHome": in_distance,
        "TotalWorkingYears": in_total_years,
        "YearsAtCompany": min(in_company_years, in_total_years),
        "YearsInCurrentRole": min(in_role_years, min(in_company_years, in_total_years)),
        "YearsWithCurrManager": min(in_mgr_years, min(in_company_years, in_total_years)),
        "YearsSinceLastPromotion": min(in_promo_years, min(in_company_years, in_total_years)),
        "JobSatisfaction": in_job_sat,
        "EnvironmentSatisfaction": in_env_sat,
        "WorkLifeBalance": in_wlb,
    }
    input_df = build_model_input(user_payload, feature_cols, feature_medians)
    prob_leave = float(model.predict_proba(input_df)[0, 1])
    pred_class = int(model.predict(input_df)[0])

    if prob_leave >= 0.50:
        risk_tier = "High Risk (Educational Estimate)"
    elif prob_leave >= 0.30:
        risk_tier = "Moderate Risk (Educational Estimate)"
    else:
        risk_tier = "Low Risk (Educational Estimate)"

    with st.container(border=True):
        res_col1, res_col2 = st.columns(2)
        with res_col1:
            st.metric("Predicted Attrition Probability", f"{prob_leave:.2%}", border=True)
        with res_col2:
            st.metric("Estimated Risk Category", risk_tier, border=True)
        st.caption(
            f"Model binary classification at 50% threshold: "
            f"{'Attrition = Yes (1)' if pred_class == 1 else 'Attrition = No (0)'}. "
            "Background numerical features not shown in the form use dataset medians."
        )
