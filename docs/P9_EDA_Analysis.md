# P9: Exploratory Data Analysis (EDA), KPIs, and Statistical Findings

**Project:** Employee Attrition Analysis and Prediction  
**Stage:** P9 — Exploratory Data Analysis, KPI Calculation & Visualization  
**Notebook:** [employee_attrition_eda.ipynb](../notebooks/employee_attrition_eda.ipynb)  
**KPI Export:** [kpis.json](../reports/kpis.json)

---

## 1. Core KPI Summary & SQL Cross-Check

All `11` project KPIs were computed in Python from `data/cleaned/hr_attrition_cleaned.csv` and cross-checked directly against the P8 SQL CSV outputs (`reports/sql_results/`). Every overlapping count and rate matched identically.

### 1.1 Overall Workforce KPIs

| KPI | Observed Value |
| :--- | :---: |
| **Total Employees** | `1,470` |
| **Employees Who Left (`Attrition = Yes`)** | `237` |
| **Employees Retained (`Attrition = No`)** | `1,233` |
| **Overall Attrition Rate** | **`16.12%`** |
| **Average Monthly Income** | **`$6,502.93`** |
| **Average Age** | **`36.92 years`** |

### 1.2 Segmented Attrition Breakdowns

#### By Department (Matches SQL Query 2)
| Department | Employees | Attrition Count | Attrition Rate (%) |
| :--- | :---: | :---: | :---: |
| `Sales` | 446 | 92 | **20.63%** |
| `Human Resources` | 63 | 12 | **19.05%** |
| `Research & Development` | 961 | 133 | **13.84%** |

#### By Job Role (Matches SQL Query 3)
| Job Role | Employees | Attrition Count | Attrition Rate (%) |
| :--- | :---: | :---: | :---: |
| `Sales Representative` | 83 | 33 | **39.76%** |
| `Laboratory Technician` | 259 | 62 | **23.94%** |
| `Human Resources` | 52 | 12 | **23.08%** |
| `Sales Executive` | 326 | 57 | **17.48%** |
| `Research Scientist` | 292 | 47 | **16.10%** |
| `Manufacturing Director` | 145 | 10 | **6.90%** |
| `Healthcare Representative` | 131 | 9 | **6.87%** |
| `Manager` | 102 | 5 | **4.90%** |
| `Research Director` | 80 | 2 | **2.50%** |

#### By Age Group (Matches SQL Query 4)
| Age Group | Employees | Attrition Count | Attrition Rate (%) |
| :--- | :---: | :---: | :---: |
| `18-25` | 123 | 44 | **35.77%** |
| `26-35` | 606 | 116 | **19.14%** |
| `36-45` | 468 | 43 | **9.19%** |
| `46-55` | 226 | 26 | **11.50%** |
| `56+` | 47 | 8 | **17.02%** |

#### By Gender
| Gender | Employees | Attrition Count | Attrition Rate (%) |
| :--- | :---: | :---: | :---: |
| `Male` | 882 | 150 | **17.01%** |
| `Female` | 588 | 87 | **14.80%** |

#### By OverTime Status (Matches SQL Query 5)
| OverTime | Employees | Attrition Count | Attrition Rate (%) |
| :--- | :---: | :---: | :---: |
| `Yes` | 416 | 127 | **30.53%** |
| `No` | 1,054 | 110 | **10.44%** |

---

## 2. Chart Explanations (`charts/`)

| Chart File | What It Shows & Key Takeaway |
| :--- | :--- |
| [01_overall_attrition_distribution.png](../charts/01_overall_attrition_distribution.png) | Shows the binary target imbalance: `1,233` retained (`83.88%`) vs. `237` leavers (`16.12%`). |
| [02_attrition_by_department.png](../charts/02_attrition_by_department.png) | Compares department turnover against the `16.12%` company baseline; `Sales` (`20.63%`) and `Human Resources` (`19.05%`) exceed the average while `R&D` (`13.84%`) is lower in rate yet highest in headcount volume. |
| [03_attrition_by_job_role.png](../charts/03_attrition_by_job_role.png) | Ranks all `9` roles horizontally; `Sales Representative` (`39.76%`), `Laboratory Technician` (`23.94%`), and `Human Resources` (`23.08%`) experience severe turnover compared to `Research Director` (`2.50%`) and `Manager` (`4.90%`). |
| [04_attrition_by_age_group.png](../charts/04_attrition_by_age_group.png) | Highlights steep early-career turnover (`35.77%` for `18-25`), stabilizing in mid-career (`9.19%` for `36-45`) and rising slightly again near retirement (`17.02%` for `56+`). |
| [05_attrition_by_overtime.png](../charts/05_attrition_by_overtime.png) | Demonstrates that employees working overtime leave at **`30.53%`**—nearly triple the **`10.44%`** rate of non-overtime staff. |
| [06_monthly_income_by_attrition.png](../charts/06_monthly_income_by_attrition.png) | Boxplot comparing pay distributions: employees who left earned significantly less on average (`$4,787` mean) than those who stayed (`$6,833` mean). |
| [07_top_attrition_drivers.png](../charts/07_top_attrition_drivers.png) | Ranks the top 5 statistically significant factors associated with attrition by association strength (Cramér's V / `|r|`). |

---

## 3. Statistical Hypothesis Testing Results

### 3.1 Chi-Square Tests (Categorical & Ordinal Variables)

Twelve of `16` categorical/ordinal features showed statistically significant associations with `Attrition` (`p < 0.05`). Notably, `Gender` (`p = 0.2906`), `Education` (`p = 0.5455`), `RelationshipSatisfaction` (`p = 0.1550`), and `PerformanceRating` (`p = 0.9901`) were **not** statistically significant.

| Feature | $\chi^2$ Statistic | $p$-value | Cramér's $V$ | Significant ($\alpha = 0.05$) |
| :--- | :---: | :---: | :---: | :---: |
| `OverTime` | `87.564` | `8.16e-21` | `0.2441` | Yes |
| `JobRole` | `86.190` | `2.75e-15` | `0.2421` | Yes |
| `JobLevel` | `72.529` | `6.63e-15` | `0.2221` | Yes |
| `StockOptionLevel` | `60.598` | `4.38e-13` | `0.2030` | Yes |
| `MaritalStatus` | `46.164` | `9.46e-11` | `0.1772` | Yes |
| `JobInvolvement` | `28.492` | `2.86e-06` | `0.1392` | Yes |
| `BusinessTravel` | `24.182` | `5.61e-06` | `0.1283` | Yes |
| `EnvironmentSatisfaction` | `22.504` | `5.12e-05` | `0.1237` | Yes |
| `JobSatisfaction` | `17.505` | `5.56e-04` | `0.1091` | Yes |
| `WorkLifeBalance` | `16.325` | `9.73e-04` | `0.1054` | Yes |
| `EducationField` | `16.025` | `6.77e-03` | `0.1044` | Yes |
| `Department` | `10.796` | `4.53e-03` | `0.0857` | Yes |
| `RelationshipSatisfaction` | `5.241` | `1.55e-01` | `0.0597` | No |
| `Education` | `3.074` | `5.46e-01` | `0.0457` | No |
| `Gender` | `1.117` | `2.91e-01` | `0.0276` | No |
| `PerformanceRating` | `0.000` | `9.90e-01` | `0.0003` | No |

### 3.2 Welch's Two-Sample T-Tests & Point-Biserial Correlation (Numerical Variables)

Nine of `14` numerical variables showed statistically significant differences between leavers and stayers (`p < 0.05`):

| Feature | Mean (Left) | Mean (Stayed) | $t$-statistic | $p$-value | Correlation ($r$) | Significant ($\alpha = 0.05$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `TotalWorkingYears` | `8.24` | `11.86` | `-7.019` | `1.16e-11` | `-0.1711` | Yes |
| `YearsInCurrentRole` | `2.90` | `4.48` | `-6.847` | `3.19e-11` | `-0.1605` | Yes |
| `MonthlyIncome` | `4,787.09` | `6,832.74` | `-7.483` | `4.43e-13` | `-0.1598` | Yes |
| `Age` | `33.61` | `37.56` | `-5.828` | `1.38e-08` | `-0.1592` | Yes |
| `YearsWithCurrManager` | `2.85` | `4.37` | `-6.633` | `1.19e-10` | `-0.1562` | Yes |
| `YearsAtCompany` | `5.13` | `7.37` | `-5.283` | `2.29e-07` | `-0.1344` | Yes |
| `DistanceFromHome` | `10.63` | `8.92` | `+2.888` | `4.14e-03` | `+0.0779` | Yes |
| `TrainingTimesLastYear` | `2.62` | `2.83` | `-2.331` | `2.04e-02` | `-0.0595` | Yes |
| `DailyRate` | `750.36` | `812.50` | `-2.179` | `3.00e-02` | `-0.0567` | Yes |
| `NumCompaniesWorked` | `2.94` | `2.65` | `+1.575` | `1.16e-01` | `+0.0435` | No |
| `YearsSinceLastPromotion` | `1.95` | `2.23` | `-1.288` | `1.99e-01` | `-0.0330` | No |
| `MonthlyRate` | `14,559.31` | `14,265.78` | `+0.576` | `5.65e-01` | `+0.0152` | No |
| `PercentSalaryHike` | `15.10` | `15.23` | `-0.504` | `6.14e-01` | `-0.0135` | No |
| `HourlyRate` | `65.57` | `65.95` | `-0.265` | `7.91e-01` | `-0.0068` | No |

---

## 4. Top 5 Ranked Factors Associated with Attrition

Ranking all statistically significant features (`p < 0.05`) on a unified `[0, 1]` effect-size scale (**Cramér's $V$** for categorical features and **`|r|`** for numerical features):

| Rank | Factor | Statistical Test | Association Strength | $p$-value | Practical Interpretation |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **1** | **`OverTime`** | Chi-Square | **`0.2441`** | `8.16e-21` | Overtime workers leave at `30.53%` vs. `10.44%` for non-overtime workers. |
| **2** | **`JobRole`** | Chi-Square | **`0.2421`** | `2.75e-15` | Churn concentrates heavily in `Sales Representative` (`39.76%`), `Laboratory Technician` (`23.94%`), and `Human Resources` (`23.08%`). |
| **3** | **`JobLevel`** | Chi-Square | **`0.2221`** | `6.63e-15` | Entry-level staff have much higher attrition than senior managers and directors. |
| **4** | **`StockOptionLevel`** | Chi-Square | **`0.2030`** | `4.38e-13` | Employees without stock options (`level 0`) show elevated turnover compared to equity-holding peers. |
| **5** | **`MaritalStatus`** | Chi-Square | **`0.1772`** | `9.46e-11` | `Single` employees exhibit higher mobility and attrition than `Married` or `Divorced` employees. |

> **Top Numerical Drivers (Ranks 6–10):** `TotalWorkingYears` (`|r| = 0.1711`), `YearsInCurrentRole` (`|r| = 0.1605`), `MonthlyIncome` (`|r| = 0.1598`), `Age` (`|r| = 0.1592`), and `YearsWithCurrManager` (`|r| = 0.1562`). Notice that `JobLevel`, `TotalWorkingYears`, `MonthlyIncome`, and `Age` reflect closely related career-stage and compensation dynamics.

---

## 5. Preliminary Data-Backed HR Recommendations

1. **Audit and Cap Excessive Overtime:** Because `OverTime` is the `#1` statistical driver (`30.53%` vs. `10.44%` attrition), HR and department leads—especially in `Sales` and `Laboratory Technician` teams—should monitor consecutive overtime hours, rebalance workloads, or provide compensatory time off.
2. **Launch Targeted Retention for High-Risk Roles & Early-Career Staff:** `Sales Representative` (`39.76%` attrition) and employees aged `18-25` (`35.77%` attrition) show the steepest turnover. Structured onboarding, clearer commission/quota support in Sales, and 12-month career path check-ins (`YearsInCurrentRole` mean `2.90` vs. `4.48`) can reduce early exits.
3. **Review Entry-Level Compensation & Equity/Retention Incentives:** Employees who left earned `$2,045.65` less per month on average (`$4,787.09` vs. `$6,832.74`), and both `JobLevel` (`V = 0.2221`) and `StockOptionLevel` (`V = 0.2030`) rank in the top 4 drivers. Reviewing pay bands and expanding stock/retention bonus eligibility for high-performing junior/mid-level roles may improve retention.

---

## 6. Limitations

- **Association vs. Causation:** Chi-square and t-tests measure statistical association, not causal proof. Confounding exists across correlated features (for example, `JobLevel`, `Age`, `TotalWorkingYears`, and `MonthlyIncome` move together).
- **Cross-Sectional Snapshot:** The dataset provides a static snapshot without hire/exit timestamps, voluntary vs. involuntary termination flags, or exit-interview text.
- **Class Imbalance:** Only `16.12%` (`237` of `1,470`) of records represent attrition (`Yes`), meaning upcoming predictive models (P10+) must handle imbalance carefully and report Precision, Recall, F1-score, and ROC-AUC rather than accuracy alone.
- **Public Benchmark Scope:** Figures reflect the IBM HR Analytics Kaggle dataset and should be recalibrated on real internal company HRIS data before operational HR policy rollout.
