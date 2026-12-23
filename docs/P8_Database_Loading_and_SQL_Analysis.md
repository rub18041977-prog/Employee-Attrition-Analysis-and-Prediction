# P8: Database Loading and SQL Analysis Report

**Project:** Employee Attrition Analysis and Prediction  
**Stage:** P8 — Database Loading and SQL Analysis  
**Related Files:**
- Schema: [schema.sql](../sql/schema.sql)
- Queries: [analysis_queries.sql](../sql/analysis_queries.sql)
- Loader Script: [load_database.py](../scripts/load_database.py)
- SQL Runner Script: [run_sql_analysis.py](../scripts/run_sql_analysis.py)
- SQLite Database: `data/employee_attrition.db`
- Combined Summary: [sql_analysis_summary.md](../reports/sql_analysis_summary.md)
- SQLite vs. Oracle Notes: [P8_SQL_Analysis.md](P8_SQL_Analysis.md)

---

## 1. Database Creation and Table Structure

The SQLite database `data/employee_attrition.db` was created using [schema.sql](../sql/schema.sql) with foreign-key enforcement enabled (`PRAGMA foreign_keys = ON;`). It contains **5 normalized tables**:

| Table | Primary Key | Foreign Keys | Purpose | Loaded Rows |
| :--- | :--- | :--- | :--- | :---: |
| `departments` | `department_id` | — | Unique organizational departments | `3` |
| `job_roles` | `job_role_id` | — | Unique employee job roles | `9` |
| `employees` | `employee_id` | `department_id`, `job_role_id` | Core demographics, work conditions, and attrition flag | `1,470` |
| `compensation_and_tenure` | `employee_id` | `employee_id` (`employees`) | 1-to-1 pay, stock option, and tenure history | `1,470` |
| `employee_surveys` | `employee_id` | `employee_id` (`employees`) | 1-to-1 satisfaction, involvement, performance, and work-life ratings | `1,470` |

---

## 2. How Data Was Loaded Without Duplicates

[load_database.py](../scripts/load_database.py) loads `data/cleaned/hr_attrition_cleaned.csv` (`1,470` rows × `31` columns) into SQLite safely:

1. **Idempotent Schema Reset:** Executes `sql/schema.sql`, which runs `DROP TABLE IF EXISTS` in dependency order before recreating all 5 tables. Re-running `scripts/load_database.py` never creates duplicate records.
2. **Lookup Population:** Extracts sorted unique `Department` (`3`) and `JobRole` (`9`) names and builds lookup dictionaries mapping names to their generated `department_id` and `job_role_id`.
3. **Transactional Row Loading:** Inside a `with conn:` transaction, inserts each employee into `employees`, captures `cursor.lastrowid` as `employee_id`, and inserts the matching child records into `compensation_and_tenure` and `employee_surveys`.
4. **Error Handling & Verification:** Checks input file existence, catches `sqlite3.Error`, and verifies `employees` row count equals `1,470`. Running the loader twice consecutively verified identical counts (`3`, `9`, `1,470`, `1,470`, `1,470`).

---

## 3. Purpose of All 7 SQL Queries

| Query # | Export CSV (`reports/sql_results/`) | Business Purpose |
| :---: | :--- | :--- |
| **1** | `01_overall_attrition.csv` | Establish baseline headcount, total leavers, total stayers, and overall attrition rate. |
| **2** | `02_attrition_by_department.csv` | Identify which departments have the highest attrition rate and largest share of total attrition. |
| **3** | `03_attrition_by_job_role.csv` | Rank all `9` job roles by attrition rate and volume to pinpoint high-turnover roles. |
| **4** | `04_attrition_by_age_group.csv` | Group ages into `18-25`, `26-35`, `36-45`, `46-55`, and `56+` via `CASE` to evaluate life-stage turnover patterns. |
| **5** | `05_attrition_by_overtime.csv` | Compare attrition between overtime (`Yes`) and non-overtime (`No`) employees. |
| **6** | `06_income_and_satisfaction_by_attrition.csv` | Join compensation and survey tables to compare income and satisfaction averages between leavers and stayers. |
| **7** | `07_attrition_by_years_since_promotion.csv` | Bucket `years_since_last_promotion` (`0 years`, `1-2 years`, `3-5 years`, `6+ years`) via `CASE` to examine promotion stagnation and attrition. |

---

## 4. Actual Query Results and Key Observations

All SQL totals matched the cleaned CSV (`1,470` total employees, `237` attrition `'Yes'`, `1,233` attrition `'No'`).

### Query 1: Overall Attrition
- **Total Employees:** `1,470` | **Attrition Count:** `237` | **Retained Count:** `1,233` | **Overall Attrition Rate:** `16.12%`

### Query 2: Attrition by Department
| Department | Employees | Attrition | Attrition Rate (%) | Share of Total Attrition (%) |
| :--- | :---: | :---: | :---: | :---: |
| `Sales` | 446 | 92 | **20.63%** | 38.82% |
| `Human Resources` | 63 | 12 | **19.05%** | 5.06% |
| `Research & Development` | 961 | 133 | **13.84%** | 56.12% |

- **Observation:** `Sales` has the highest attrition rate (`20.63%`), while `Research & Development` has the lowest rate (`13.84%`) yet contributes the most total resignations (`133`, or `56.12%` of all leavers) due to its large headcount.

### Query 3: Attrition by Job Role
- **Highest-Attrition Roles:** `Sales Representative` (`39.76%`, `33/83`), `Laboratory Technician` (`23.94%`, `62/259`), and `Human Resources` (`23.08%`, `12/52`).
- **Lowest-Attrition Roles:** `Research Director` (`2.50%`, `2/80`), `Manager` (`4.90%`, `5/102`), `Healthcare Representative` (`6.87%`, `9/131`), and `Manufacturing Director` (`6.90%`, `10/145`).

### Query 4: Attrition by Age Group
- `18-25`: **35.77%** (`44/123`) — highest rate among all age brackets.
- `26-35`: **19.14%** (`116/606`) — largest absolute number of leavers (`116`).
- `36-45`: **9.19%** (`43/468`) — lowest attrition rate.
- `46-55`: **11.50%** (`26/226`) | `56+`: **17.02%** (`8/47`).

### Query 5: OverTime Comparison
- **OverTime = Yes:** `30.53%` attrition (`127/416` employees).
- **OverTime = No:** `10.44%` attrition (`110/1,054` employees).
- **Observation:** Overtime workers leave at nearly **3×** the rate of non-overtime workers.

### Query 6: Monthly Income & Satisfaction Comparison
- **Left (`Yes`, n=237):** Average Monthly Income = **`4,787.09`** (range `1,009`–`19,859`), Avg Job Satisfaction = **`2.47`**, Avg Environment Satisfaction = **`2.46`**, Avg Work-Life Balance = **`2.66`**.
- **Stayed (`No`, n=1,233):** Average Monthly Income = **`6,832.74`** (range `1,051`–`19,999`), Avg Job Satisfaction = **`2.78`**, Avg Environment Satisfaction = **`2.77`**, Avg Work-Life Balance = **`2.78`**.
- **Observation:** Employees who left earned on average `2,045.65` less per month and reported lower satisfaction and work-life balance scores.

### Query 7: Years Since Last Promotion
- `0 years`: `18.93%` (`110/581`, avg monthly income `5,499.64`)
- `1-2 years`: `14.73%` (`76/516`, avg monthly income `5,945.66`)
- `3-5 years`: `10.13%` (`16/158`, avg monthly income `8,025.70`)
- `6+ years`: `16.28%` (`35/215`, avg monthly income `9,432.55`)
- **Observation:** Early-tenure/recently joined employees (`0 years` since promotion) show the highest attrition rate (`18.93%`), attrition drops through `3-5 years` (`10.13%`), and then rises again at `6+ years` (`16.28%`) despite higher average pay.

---

## 5. How to Rerun the Scripts

From the project root directory, run:

```powershell
# 1. Create/reset SQLite database and load cleaned data (safe to rerun)
python scripts/load_database.py

# 2. Run all 7 SQL queries, export CSVs, verify totals, and update summary markdown
python scripts/run_sql_analysis.py
```
