# P3: Software Requirements Specification (SRS)

**Project:** Employee Attrition Analysis and Prediction  
**Course:** HCL Career Shaper  
**Related Documents:** [P1_Problem_Statement.md](P1_Problem_Statement.md), [P2_Project_Synopsis.md](P2_Project_Synopsis.md)

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) defines the functional, non-functional, data, and acceptance requirements for the **Employee Attrition Analysis and Prediction** project. It serves as the technical blueprint connecting the approved problem statement (P1) and project synopsis (P2) to implementation across Excel, Python, SQL, Jupyter Notebook, Power BI, and Streamlit.

### 1.2 Scope
The system analyzes historical HR employee records to:
1. Quantify overall attrition and identify high-risk workforce segments across key dimensions.
2. Determine statistically significant drivers of employee turnover.
3. Train and compare supervised machine learning classification models to flag employees at risk of attrition.
4. Present findings and retention recommendations through an interactive Power BI dashboard, analytical report, and supporting course artifacts (SQL queries, Jupyter Notebook, and a local Streamlit interface where required).

**Out of Scope:** Live HRIS integration, real-time production deployment, deep learning models, and external market salary benchmarking (as defined in P2).

### 1.3 Tools & Technology Stack
- **Primary Tools:** Microsoft Excel, Python, Power BI
- **Additional Course Workflow Tools:** SQL, Jupyter Notebook, Streamlit

---

## 2. Overall Description

### 2.1 Target Users & Stakeholders
| User / Role | Purpose of Use |
| :--- | :--- |
| **HR Analysts & HR Managers** | Explore attrition trends, review high-risk segments, and act on retention recommendations via the Power BI dashboard and report. |
| **Department / Team Leads** | Understand turnover drivers (such as overtime or role-specific attrition) within their teams. |
| **Project Author / Data Analyst Student** | Execute data inspection, cleaning, SQL querying, statistical testing, model training, and evaluation. |
| **Course Evaluators / Reviewers** | Assess technical completeness, methodology, reproducibility, and alignment with HCL Career Shaper deliverables. |

### 2.2 Assumptions
- The project uses a static, publicly available historical dataset (**IBM HR Analytics Employee Attrition & Performance** from Kaggle).
- The raw dataset remains unaltered in `data/raw/`, and all transformations are saved separately in `data/cleaned/`.
- Standard open-source Python data science libraries (`pandas`, `numpy`, `scikit-learn`, `matplotlib`, `seaborn`, `streamlit`, etc.) are available in the local environment.

### 2.3 Constraints
- **Class Imbalance:** Attrition datasets typically contain substantially fewer leavers than stayers (noted in P1 as approximately 16% attrition), so accuracy alone cannot be used to evaluate models.
- **No Synthetic Fabrication:** Analysis, statistical results, and model metrics must be derived strictly from the actual dataset; the 70% recall target is an objective rather than a guaranteed outcome and must be reported honestly.
- **Offline / Local Execution:** All scripts, notebooks, SQL queries, Power BI dashboards, and local Streamlit views run offline on local files without live company data.
- **Beginner-Friendly Reproducibility:** Code and workflows must remain modular, well-documented, and testable using `pytest`.

---

## 3. Functional Requirements

| ID | Requirement | Priority |
| :--- | :--- | :--- |
| **FR1** | **Raw Data Ingestion & Preservation:** Store the original downloaded dataset CSV in `data/raw/` without modification and verify its dimensions, schema, missing values, and duplicates. | High |
| **FR2** | **Excel Inspection & Initial Cleaning:** Perform initial data checks, summary tables, and baseline cleaning verification in Excel prior to downstream processing. | High |
| **FR3** | **Data Cleaning & Preprocessing Pipeline:** Clean, standardize, and encode dataset features in Python (handling any missing values, duplicates, constant columns, or categorical encodings) and export the cleaned dataset to `data/cleaned/`. | High |
| **FR4** | **SQL Analysis:** Load the structured employee data into SQL and write queries to compute overall attrition rate and segmented workforce metrics. | Medium |
| **FR5** | **Attrition Profiling (EDA):** Calculate the overall attrition rate and break it down across at least 5 dimensions: department, job role, age group, gender, and overtime status, saving visual charts in `charts/`. | High |
| **FR6** | **Statistical Driver Identification:** Run statistical hypothesis tests (chi-square for categorical variables and t-test for numerical variables) and correlation analysis to rank the top 5 factors associated with attrition. | High |
| **FR7** | **Predictive Modeling & Comparison:** Build and compare at least 3 classification models (Logistic Regression, Random Forest, and Decision Tree or XGBoost) in Jupyter Notebook/Python to predict employee attrition. | High |
| **FR8** | **Class Imbalance Handling & Evaluation:** Address class imbalance (e.g., via class weights or SMOTE if implemented) and report precision, recall, F1-score, confusion matrix, and ROC-AUC for each model. | High |
| **FR9** | **Power BI Dashboard:** Build an interactive Power BI dashboard in `dashboard/` containing at least 5 visualizations covering attrition KPIs, high-risk segments, and key drivers. | High |
| **FR10** | **Streamlit Course Interface:** Provide a lightweight local Streamlit application in `scripts/` as part of the course workflow to explore attrition insights and test model predictions locally (without live production deployment). | Medium |
| **FR11** | **Retention Recommendations & Reporting:** Document 3 data-backed retention recommendations for HR and compile the final project report in `reports/`. | High |
| **FR12** | **Automated Validation Tests:** Include `pytest` unit/data validation tests in `tests/` to verify cleaned data integrity and pipeline behavior. | Medium |

---

## 4. Non-Functional Requirements

| ID | Requirement | How It Is Measured |
| :--- | :--- | :--- |
| **NFR1** | **Data Integrity & Immutability** | Raw file checksum/size and row count in `data/raw/` remain unchanged after all scripts run; automated checks confirm no unintended overwrites. |
| **NFR2** | **Reproducibility** | Running the documented cleaning, SQL, and modeling scripts/notebooks from scratch with fixed random seeds produces consistent outputs and metrics. |
| **NFR3** | **Model Evaluation Honesty** | All models are evaluated on a held-out test split (e.g., stratified train-test split) reporting Precision, Recall, F1-score, and ROC-AUC without data leakage. |
| **NFR4** | **Usability & Clarity** | Power BI dashboard visuals, Python charts, and Streamlit controls use clear labels, titles, units, and color contrast understandable by non-technical HR stakeholders. |
| **NFR5** | **Maintainability & Structure** | Project files strictly follow the organized repository layout (`data/`, `notebooks/`, `scripts/`, `sql/`, `charts/`, `dashboard/`, `reports/`, `tests/`, `docs/`). |
| **NFR6** | **Performance** | Local data processing, SQL queries, and model training on the dataset (~1,470 records) complete within seconds on a standard laptop. |
| **NFR7** | **Code Quality & Documentation** | Python scripts include clear docstrings/comments, dependencies are listed in `requirements.txt`, and validation tests pass via `pytest`. |

---

## 5. Data Requirements

1. **Dataset Source:** IBM HR Analytics Employee Attrition & Performance dataset from Kaggle (expected CSV file: `WA_Fn-UseC_-HR-Employee-Attrition.csv`).
2. **Expected Structure:** Planned size from synopsis (P2) is approximately 1,470 employee records and 35 attributes covering demographics, compensation, work conditions, job satisfaction, and career history; exact dimensions and types must be verified upon inspection in P4.
3. **Target Variable:** `Attrition` (binary outcome indicating whether an employee left or stayed).
4. **Data Quality Rules:**
   - Raw data must never be edited in place.
   - Missing values, duplicate records, and zero-variance/identifier columns must be explicitly checked and documented before modeling.
   - Categorical and ordinal features must be documented in a data dictionary before encoding.
5. **Privacy & Ethics:** The dataset contains anonymized/benchmark HR attributes without personal identifiers (names, emails, or government IDs); no external private employee data shall be added.

---

## 6. Acceptance Criteria

The project will be considered complete and acceptable when all of the following criteria are verified:

1. **Documentation Complete:** `P1_Problem_Statement.md`, `P2_Project_Synopsis.md`, `P3_SRS.md`, and `P4_Dataset_Inspection.md` are complete inside `docs/`, and the final report is saved in `reports/`.
2. **Data Pipeline Verified:** The unmodified original CSV exists in `data/raw/`, the cleaned dataset exists in `data/cleaned/`, and Excel + SQL + Python outputs agree on record counts and overall attrition rate.
3. **EDA & Driver Analysis Complete:** Attrition rate is profiled across at least 5 required dimensions (department, job role, age group, gender, overtime), and statistical tests + correlation identify and rank the top 5 attrition drivers.
4. **Modeling Complete:** At least 3 classification models are trained and compared with Precision, Recall, F1-score, and ROC-AUC reported honestly (aiming for ≥70% recall on the attrition class, with class-imbalance strategy clearly documented).
5. **Visualizations & App Ready:** A Power BI dashboard (`.pbix`) with at least 5 visuals exists in `dashboard/`, exported charts exist in `charts/`, SQL scripts exist in `sql/`, and the Streamlit script runs locally without errors.
6. **Actionable Output Delivered:** At least 3 specific, data-backed HR retention recommendations and automated validation tests (`pytest` passing) are included.
