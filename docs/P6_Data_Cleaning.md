# P6: Data Cleaning Report

**Project:** Employee Attrition Analysis and Prediction  
**Stage:** P6 — Data Cleaning & Preprocessing  
**Cleaning Script:** [clean_data.py](../scripts/clean_data.py)

---

## 1. Overview & Data Preservation

- **Input Raw File:** `data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv` (`227,977` bytes — preserved unmodified)
- **Raw Dimensions:** `1,470` rows × `35` columns
- **Analytical Cleaned Output:** `data/cleaned/hr_attrition_cleaned.csv` (`1,470` rows × `31` columns)
- **Modeling Output:** `data/cleaned/hr_attrition_modeling.csv` (`1,470` rows × `44` numeric columns)
- **Quality Log:** `data/cleaned/data_quality_log.csv`
- **Records Preserved:** `1,470` of `1,470` employee records (`100%` preserved; `0` rows removed)

---

## 2. Data Quality Checks Performed

| Check | Outcome | Rows Affected |
| :--- | :--- | :---: |
| **Missing Values** | Checked all `35` columns; `0` missing/null values found. | `0` |
| **Exact Duplicate Rows** | Checked full-row duplicates across `1,470` records; none found. | `0` |
| **Duplicate `EmployeeNumber`** | Verified all `1,470` `EmployeeNumber` values are unique. | `0` |
| **Inconsistent Text / Whitespace** | Stripped leading/trailing whitespace across all `9` string columns; no whitespace anomalies found. | `0` |
| **Invalid Numeric / Tenure Logic** | Checked `Age >= 18`, `MonthlyIncome > 0`, `DistanceFromHome >= 1`, and tenure hierarchy (`TotalWorkingYears >= YearsAtCompany`, `YearsAtCompany >= YearsInCurrentRole`, `YearsAtCompany >= YearsSinceLastPromotion`, `YearsAtCompany >= YearsWithCurrManager`); no invalid records found. | `0` |

---

## 3. Removed Columns & Justification

Four unnecessary columns were removed from both the analytical and modeling datasets (without deleting any employee records):

| Column Removed | Reason for Removal |
| :--- | :--- |
| `EmployeeCount` | Constant column (`1` for every employee; zero variance and no analytical value). |
| `StandardHours` | Constant column (`80` for every employee; zero variance and no analytical value). |
| `Over18` | Constant column (`'Y'` for every employee; zero variance and no analytical value). |
| `EmployeeNumber` | Arbitrary unique record identifier (`1` to `2068`) with no predictive relationship to attrition. |

---

## 4. Target Conversion & Leak-Free Categorical Encoding

To support both business reporting (Excel, SQL, Power BI, EDA) and machine learning without data leakage, two separate datasets were exported:

1. **Analytical Dataset (`data/cleaned/hr_attrition_cleaned.csv`):**
   - Retains human-readable categorical labels (`Attrition` as `'Yes'`/`'No'`, `Department`, `JobRole`, `OverTime`, etc.) across `31` columns for SQL loading, Excel pivot tables, EDA, and Power BI.
2. **Modeling Dataset (`data/cleaned/hr_attrition_modeling.csv`):**
   - Converts `Attrition` to a binary integer target (`Yes = 1`, `No = 0`; observed counts: `No = 1,233`, `Yes = 237`).
   - Applies deterministic, target-free encodings that do not inspect dataset-wide statistics or target distributions:
     - `OverTime`: `'Yes' -> 1`, `'No' -> 0`
     - `BusinessTravel`: `'Non-Travel' -> 0`, `'Travel_Rarely' -> 1`, `'Travel_Frequently' -> 2`
     - Nominal columns (`Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus`): One-hot encoded (`pd.get_dummies(..., drop_first=True, dtype=int)`), expanding the feature matrix to `44` numeric columns with `0` non-numeric columns and `0` missing values.
   - **Leakage Prevention:** No target encoding, frequency encoding, or numeric feature scaling (`StandardScaler`/`MinMaxScaler`) was applied to the full dataset. Numeric scaling will be fit strictly on the training fold inside the modeling pipeline after train-test splitting.

---

## 5. Generated Data Quality Log (`data_quality_log.csv`)

| issue | rule_applied | rows_affected |
| :--- | :--- | :---: |
| Missing values check | Checked all 35 columns for null/NaN values; none imputed or dropped. | 0 |
| Duplicate rows check | Checked full-row duplicates (drop_duplicates if > 0). | 0 |
| Duplicate EmployeeNumber check | Verified EmployeeNumber uniqueness across all employee records. | 0 |
| Inconsistent text / whitespace check | Stripped leading/trailing whitespace across all string columns. | 0 |
| Invalid numeric or tenure consistency check | Verified Age >= 18, MonthlyIncome > 0, DistanceFromHome >= 1, and tenure hierarchy consistency; all employee records preserved. | 0 |
| Unnecessary column: EmployeeCount | Removed column 'EmployeeCount'. Constant column (every row equals 1; zero variance). Zero employee rows deleted. | 1470 |
| Unnecessary column: StandardHours | Removed column 'StandardHours'. Constant column (every row equals 80; zero variance). Zero employee rows deleted. | 1470 |
| Unnecessary column: Over18 | Removed column 'Over18'. Constant column (every row equals 'Y'; zero variance). Zero employee rows deleted. | 1470 |
| Unnecessary column: EmployeeNumber | Removed column 'EmployeeNumber'. Unique employee identifier with no predictive or analytical feature value. Zero employee rows deleted. | 1470 |
| Target variable encoding (modeling dataset) | Mapped Attrition ('Yes' -> 1, 'No' -> 0) in separate modeling dataset. | 1470 |
| Categorical feature encoding (modeling dataset) | Applied deterministic binary/ordinal mapping (OverTime, BusinessTravel) and one-hot encoding (drop_first=True) on nominal columns; numeric scaling deferred until after train-test split to avoid data leakage. | 1470 |
