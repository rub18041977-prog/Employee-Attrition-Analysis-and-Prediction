# SQL Analysis Summary

**Database:** `data/employee_attrition.db`  
**Queries Executed:** `7`  
**CSV Exports Directory:** `reports/sql_results/`

## Verification Checks

- Overall SQL vs CSV: total_employees=1470 (expected 1470), attrition_count=237 (expected 237), retained_count=1233 (expected 1233) -> PASS
- 02_attrition_by_department: sum(total_employees)=1470, sum(attrition_count)=237 -> PASS
- 03_attrition_by_job_role: sum(total_employees)=1470, sum(attrition_count)=237 -> PASS
- 04_attrition_by_age_group: sum(total_employees)=1470, sum(attrition_count)=237 -> PASS
- 05_attrition_by_overtime: sum(total_employees)=1470, sum(attrition_count)=237 -> PASS
- 06_income_and_satisfaction_by_attrition: sum(total_employees)=1470 -> PASS
- 07_attrition_by_years_since_promotion: sum(total_employees)=1470, sum(attrition_count)=237 -> PASS

## Query Results

### 1. Overall Employee Count, Attrition Count, and Attrition Rate
**CSV Output:** `reports/sql_results/01_overall_attrition.csv` (1 rows)

| total_employees | attrition_count | retained_count | attrition_rate_pct |
| --- | --- | --- | --- |
| 1470.0 | 237.0 | 1233.0 | 16.12 |

### 2. Attrition Rate by Department
**CSV Output:** `reports/sql_results/02_attrition_by_department.csv` (3 rows)

| department_name | total_employees | attrition_count | attrition_rate_pct | share_of_total_attrition_pct |
| --- | --- | --- | --- | --- |
| Sales | 446 | 92 | 20.63 | 38.82 |
| Human Resources | 63 | 12 | 19.05 | 5.06 |
| Research & Development | 961 | 133 | 13.84 | 56.12 |

### 3. Attrition Rate by Job Role
**CSV Output:** `reports/sql_results/03_attrition_by_job_role.csv` (9 rows)

| job_role_name | total_employees | attrition_count | attrition_rate_pct | share_of_total_attrition_pct |
| --- | --- | --- | --- | --- |
| Sales Representative | 83 | 33 | 39.76 | 13.92 |
| Laboratory Technician | 259 | 62 | 23.94 | 26.16 |
| Human Resources | 52 | 12 | 23.08 | 5.06 |
| Sales Executive | 326 | 57 | 17.48 | 24.05 |
| Research Scientist | 292 | 47 | 16.1 | 19.83 |
| Manufacturing Director | 145 | 10 | 6.9 | 4.22 |
| Healthcare Representative | 131 | 9 | 6.87 | 3.8 |
| Manager | 102 | 5 | 4.9 | 2.11 |
| Research Director | 80 | 2 | 2.5 | 0.84 |

### 4. Attrition Rate by Age Group
**CSV Output:** `reports/sql_results/04_attrition_by_age_group.csv` (5 rows)

| age_group | total_employees | attrition_count | attrition_rate_pct |
| --- | --- | --- | --- |
| 18-25 | 123 | 44 | 35.77 |
| 26-35 | 606 | 116 | 19.14 |
| 36-45 | 468 | 43 | 9.19 |
| 46-55 | 226 | 26 | 11.5 |
| 56+ | 47 | 8 | 17.02 |

### 5. Attrition Comparison by OverTime Status
**CSV Output:** `reports/sql_results/05_attrition_by_overtime.csv` (2 rows)

| overtime | total_employees | attrition_count | retained_count | attrition_rate_pct |
| --- | --- | --- | --- | --- |
| Yes | 416 | 127 | 289 | 30.53 |
| No | 1054 | 110 | 944 | 10.44 |

### 6. Average Monthly Income and Job Satisfaction by Attrition
**CSV Output:** `reports/sql_results/06_income_and_satisfaction_by_attrition.csv` (2 rows)

| attrition | total_employees | avg_monthly_income | min_monthly_income | max_monthly_income | avg_job_satisfaction | avg_environment_satisfaction | avg_work_life_balance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Yes | 237 | 4787.09 | 1009 | 19859 | 2.47 | 2.46 | 2.66 |
| No | 1233 | 6832.74 | 1051 | 19999 | 2.78 | 2.77 | 2.78 |

### 7. Attrition by Years Since Last Promotion
**CSV Output:** `reports/sql_results/07_attrition_by_years_since_promotion.csv` (4 rows)

| promotion_group | total_employees | attrition_count | attrition_rate_pct | avg_monthly_income |
| --- | --- | --- | --- | --- |
| 0 years | 581 | 110 | 18.93 | 5499.64 |
| 1-2 years | 516 | 76 | 14.73 | 5945.66 |
| 3-5 years | 158 | 16 | 10.13 | 8025.7 |
| 6+ years | 215 | 35 | 16.28 | 9432.55 |
