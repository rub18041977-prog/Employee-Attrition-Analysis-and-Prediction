# P4: Dataset Selection and Inspection Report

**Project:** Employee Attrition Analysis and Prediction  
**Stage:** P4 — Dataset Selection & Initial Inspection

---

## 1. Dataset Source & Licensing Verification

| Attribute | Verified Value |
| :--- | :--- |
| **Dataset Title** | IBM HR Analytics Employee Attrition & Performance |
| **Kaggle Reference** | `pavansubhasht/ibm-hr-analytics-attrition-dataset` |
| **Source URL** | https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset |
| **Uploader / Owner** | `pavansubhash` (`pavansubhasht`) |
| **Verified License** | `Database: Open Database, Contents: Database Contents` |
| **Last Updated on Kaggle** | `2017-03-31T06:55:16.973Z` |
| **Downloadable CSV File** | `WA_Fn-UseC_-HR-Employee-Attrition.csv` |
| **Local Raw File Path** | `data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv` |
| **Exact File Size** | `227,977` bytes (~222.63 KB) — matches Kaggle `totalBytes` (`227977`) |

> **Raw File Integrity:** The original CSV file was placed in `data/raw/` and has not been edited, cleaned, or modified.

---

## 2. Dataset Dimensions & Overall Quality Check

| Metric | Observed Result |
| :--- | :--- |
| **Number of Rows** | `1,470` |
| **Number of Columns** | `35` |
| **Total Missing Values** | `0` |
| **Duplicate Rows** | `0` |
| **Numeric (`int64`) Columns** | `26` |
| **Text / Categorical (`str`) Columns** | `9` |

---

## 3. Column Schema, Data Types, and Missing Values

| # | Column Name | Pandas Data Type | Missing Values |
| :---: | :--- | :--- | :---: |
| 1 | `Age` | `int64` | 0 |
| 2 | `Attrition` | `str` | 0 |
| 3 | `BusinessTravel` | `str` | 0 |
| 4 | `DailyRate` | `int64` | 0 |
| 5 | `Department` | `str` | 0 |
| 6 | `DistanceFromHome` | `int64` | 0 |
| 7 | `Education` | `int64` | 0 |
| 8 | `EducationField` | `str` | 0 |
| 9 | `EmployeeCount` | `int64` | 0 |
| 10 | `EmployeeNumber` | `int64` | 0 |
| 11 | `EnvironmentSatisfaction` | `int64` | 0 |
| 12 | `Gender` | `str` | 0 |
| 13 | `HourlyRate` | `int64` | 0 |
| 14 | `JobInvolvement` | `int64` | 0 |
| 15 | `JobLevel` | `int64` | 0 |
| 16 | `JobRole` | `str` | 0 |
| 17 | `JobSatisfaction` | `int64` | 0 |
| 18 | `MaritalStatus` | `str` | 0 |
| 19 | `MonthlyIncome` | `int64` | 0 |
| 20 | `MonthlyRate` | `int64` | 0 |
| 21 | `NumCompaniesWorked` | `int64` | 0 |
| 22 | `Over18` | `str` | 0 |
| 23 | `OverTime` | `str` | 0 |
| 24 | `PercentSalaryHike` | `int64` | 0 |
| 25 | `PerformanceRating` | `int64` | 0 |
| 26 | `RelationshipSatisfaction` | `int64` | 0 |
| 27 | `StandardHours` | `int64` | 0 |
| 28 | `StockOptionLevel` | `int64` | 0 |
| 29 | `TotalWorkingYears` | `int64` | 0 |
| 30 | `TrainingTimesLastYear` | `int64` | 0 |
| 31 | `WorkLifeBalance` | `int64` | 0 |
| 32 | `YearsAtCompany` | `int64` | 0 |
| 33 | `YearsInCurrentRole` | `int64` | 0 |
| 34 | `YearsSinceLastPromotion` | `int64` | 0 |
| 35 | `YearsWithCurrManager` | `int64` | 0 |

---

## 4. Inspection Summary

- The dataset dimensions (`1,470` rows × `35` columns) match the expected size noted in [P2_Project_Synopsis.md](P2_Project_Synopsis.md).
- No missing values or exact duplicate rows were detected during initial inspection.
- No data cleaning, transformations, or statistical/attrition analysis have been performed yet; those will follow in subsequent stages.
