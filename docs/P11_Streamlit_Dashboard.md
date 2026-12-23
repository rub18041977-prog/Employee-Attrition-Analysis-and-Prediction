# P11: Streamlit Interactive Dashboard Documentation

**Project:** Employee Attrition Analysis and Prediction  
**Stage:** P11 — Interactive Streamlit Dashboard  
**Application File:** [streamlit_app.py](../scripts/streamlit_app.py)

---

## 1. Overview

[streamlit_app.py](../scripts/streamlit_app.py) provides a clean, beginner-friendly interactive dashboard built on Streamlit (`1.63.0`) and Altair. It connects the cleaned analytical dataset (`data/cleaned/hr_attrition_cleaned.csv`), statistical driver findings from P9, evaluation metrics from P10 (`reports/best_model_metrics.json`), and the trained classification pipeline (`models/best_attrition_model.pkl`).

**Data-Source Attribution:** IBM HR Analytics Employee Attrition & Performance dataset (Kaggle).

---

## 2. Dashboard Features

### 2.1 Sidebar Filters
All KPI cards and exploratory charts dynamically update based on five sidebar `multiselect` filters:
- **Department** (`Sales`, `Research & Development`, `Human Resources`)
- **Job Role** (`9` roles)
- **Gender** (`Female`, `Male`)
- **OverTime** (`Yes`, `No`)
- **Age Group** (`18-25`, `26-35`, `36-45`, `46-55`, `56+`)

### 2.2 KPI Cards
Displays four live metric cards computed directly from the filtered dataset:
- **Total Employees**
- **Employees Who Left**
- **Employees Retained**
- **Attrition Rate (%)**

### 2.3 Interactive Charts
Four Altair charts respond interactively to sidebar filter selections:
1. **Attrition Distribution:** Employee counts for `No` vs. `Yes`.
2. **Attrition Rate by Department (%):** Compares turnover rates across selected departments.
3. **Attrition Rate by Job Role (%):** Horizontal bar chart ranking roles by attrition rate.
4. **Attrition Rate by OverTime (%):** Compares attrition rate between `OverTime = Yes` and `OverTime = No`.

### 2.4 P9 Key Drivers & P10 Model Performance
- Displays the **Top 5 Attrition Factors from P9** (`OverTime`, `JobRole`, `JobLevel`, `StockOptionLevel`, `MaritalStatus`) with Chi-Square Cramér's $V$ and $p$-values.
- Displays the selected best model (**`Logistic Regression (Class-Weighted)`**) and its held-out test metrics from `reports/best_model_metrics.json`:
  - **Precision:** `36.90%` (`0.3690`)
  - **Recall:** `65.96%` (`0.6596`)
  - **F1-Score:** `47.33%` (`0.4733`)
  - **ROC-AUC:** `79.86%` (`0.7986`)

### 2.5 Employee Attrition Risk Estimator (Educational Prediction)
- Uses a batched `st.form` allowing users to enter employee demographics, role, income, overtime, travel, tenure, and satisfaction scores.
- Encodes inputs into the exact `43`-column numeric schema expected by `models/best_attrition_model.pkl` (`build_model_input()`), filling background numerical fields not exposed in the form with dataset medians.
- Outputs predicted attrition probability and a risk tier (`Low < 30%`, `Moderate 30%–50%`, `High >= 50%`), clearly labeled as an **educational estimate** and **not** for real HR decisions.

---

## 3. How to Run the App Locally

From the project root directory (`Employee_Attrition_Analysis`), run:

```powershell
streamlit run scripts/streamlit_app.py
```

If Python's `streamlit` command is not on `PATH`, run:

```powershell
python -m streamlit run scripts/streamlit_app.py
```

Then open the local URL printed in the terminal (typically `http://localhost:8501`).

---

## 4. Verification Summary

- **`st.testing.v1.AppTest` Automated UI Verification:**
  - Initial load verified (`1,470` Total Employees, `237` Employees Who Left, `1,233` Employees Retained, `16.12%` Attrition Rate) with zero exceptions.
  - `Department = ["Sales"]` filter verified (`446` Total Employees, `92` Left, `354` Retained, `20.63%` Attrition Rate).
  - `OverTime = ["Yes"]` filter verified (`416` Total Employees, `127` Left, `289` Retained, `30.53%` Attrition Rate).
  - Prediction form submission verified (`31.87%` probability, `Moderate Risk (Educational Estimate)`) with zero exceptions.
- **Dependencies:** All required packages (`streamlit`, `altair`, `pandas`, `scikit-learn`, `joblib`) are already present in the environment; `requirements.txt` required no changes.
