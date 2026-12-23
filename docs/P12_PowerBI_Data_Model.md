# P12: Power BI Data Model & DAX Measures Guide

**Project:** Employee Attrition Analysis and Prediction  
**Stage:** P12 — Power BI Data Model Setup, DAX Measures & Validation  
**Source Dataset:** [hr_attrition_cleaned.csv](../data/cleaned/hr_attrition_cleaned.csv) (`1,470` rows × `31` columns)  
**Validation Benchmarks:** [kpis.json](../reports/kpis.json) and [sql_analysis_summary.md](../reports/sql_analysis_summary.md)

---

## 1. Click-by-Click Data Import in Power BI Desktop

Follow these exact steps to load `data/cleaned/hr_attrition_cleaned.csv` cleanly into Power BI Desktop:

1. **Open Power BI Desktop:**
   - Launch **Power BI Desktop** from the Windows Start Menu.
   - If the welcome splash screen opens, click **Blank report** (or close the splash dialog).
2. **Import the Cleaned CSV File:**
   - On the **Home** ribbon at the top, click **Get data** → **Text/CSV**.
   - Browse to your project folder: `Employee_Attrition_Analysis\data\cleaned\`.
   - Select `hr_attrition_cleaned.csv` and click **Open**.
3. **Preview & Transform in Power Query:**
   - In the preview dialog, verify:
     - **File Origin:** `65001: Unicode (UTF-8)`
     - **Delimiter:** `Comma`
     - **Data Type Detection:** `Based on first 200 rows`
   - Click **Transform Data** (instead of Load) so you can inspect every column's data type in **Power Query Editor** before loading.
4. **Verify Headers & Row Count:**
   - In Power Query Editor's **Applied Steps** pane on the right, confirm **Source** and **Promoted Headers** ran automatically (column names like `Age`, `Attrition`, `Department`, `MonthlyIncome` should appear as headers, not `Column1`, `Column2`).
   - Check the bottom-left status bar: it should show `31 columns`.

---

## 2. Inspect and Set Column Data Types

In **Power Query Editor**, click the data-type icon on the left side of each column header (`123` = Whole Number, `ABC` = Text) and confirm all `31` columns match the table below:

| Power BI Data Type | Columns in `hr_attrition_cleaned.csv` | Count |
| :--- | :--- | :---: |
| **Text (`ABC`)** | `Attrition`, `BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus`, `OverTime` | `8` |
| **Whole Number (`123`)** | `Age`, `DailyRate`, `DistanceFromHome`, `Education`, `EnvironmentSatisfaction`, `HourlyRate`, `JobInvolvement`, `JobLevel`, `JobSatisfaction`, `MonthlyIncome`, `MonthlyRate`, `NumCompaniesWorked`, `PercentSalaryHike`, `PerformanceRating`, `RelationshipSatisfaction`, `StockOptionLevel`, `TotalWorkingYears`, `TrainingTimesLastYear`, `WorkLifeBalance`, `YearsAtCompany`, `YearsInCurrentRole`, `YearsSinceLastPromotion`, `YearsWithCurrManager` | `23` |

### Important Power BI Modeling Tip (Prevent Accidental Summing)
Power BI automatically tries to sum any numeric column (`Σ` icon). Once loaded into **Model view** or **Data view**, select coded/rating columns (`Education`, `EnvironmentSatisfaction`, `JobInvolvement`, `JobLevel`, `JobSatisfaction`, `PerformanceRating`, `RelationshipSatisfaction`, `StockOptionLevel`, `WorkLifeBalance`), open the **Column tools** ribbon → **Properties / Summarization**, and set **Summarization = Don't summarize**. This prevents Power BI from summing satisfaction scores (e.g., `1–4`) instead of grouping or averaging them.

### Load & Save Initial File
- In Power Query Editor, click **Home** → **Close & Apply**.
- Save your Power BI project inside `dashboard/` as `Employee_Attrition_Dashboard.pbix` (**File** → **Save as**).

---

## 3. Date Table Check & Relationship Design

### 3.1 Should You Create a Date Table?
- **No — do NOT create a Date table.**
- Inspection of `data/cleaned/hr_attrition_cleaned.csv` confirms there is **no calendar date column** (no hire date, termination date, or snapshot date). Columns such as `Age`, `TotalWorkingYears`, `YearsAtCompany`, and `YearsSinceLastPromotion` are integer durations in years, not calendar dates.
- Never invent a fake date column just to add a Date table; time-intelligence DAX (`TOTALYTD`, `SAMEPERIODLASTYEAR`) is not applicable to a static snapshot dataset.

### 3.2 Relationships & Why a Single-Table Model Is Appropriate
- When you import `hr_attrition_cleaned.csv`, Power BI contains **one table** (`hr_attrition_cleaned`, `1,470` rows × `31` columns), so no table-to-table relationships are needed in **Model view**.
- *(Optional note: If you ever connected directly to the normalized SQLite tables from P7/P8—`departments`, `job_roles`, `employees`, `compensation_and_tenure`, `employee_surveys`—you would link `departments[department_id]` 1:* `employees[department_id]`, `job_roles[job_role_id]` 1:* `employees[job_role_id]`, and `employees[employee_id]` 1:1 to the two child tables.)*
- **Why a single-table model is ideal here:**
  1. **One Grain (`1 row = 1 employee`):** There are no multiple fact tables (like monthly payroll transactions or daily attendance logs) that require star-schema joins.
  2. **Small Size (`1,470` rows):** A flat 31-column table loads instantaneously in Power BI's VertiPaq engine.
  3. **Simpler, Error-Free DAX for Beginners:** Every filter (`Department`, `JobRole`, `OverTime`, `Gender`, `Age`) lives in the same table, avoiding cross-filtering direction mistakes.

### 3.3 Optional Calculated Column for `Age Group` (Recommended for Slicers & Charts)
To match P8 SQL Query 4 and P9 EDA age brackets (`18-25`, `26-35`, `36-45`, `46-55`, `56+`), go to **Data view** → select `hr_attrition_cleaned` → click **New column** and enter:

```dax
Age Group =
SWITCH(
    TRUE(),
    hr_attrition_cleaned[Age] <= 25, "18-25",
    hr_attrition_cleaned[Age] <= 35, "26-35",
    hr_attrition_cleaned[Age] <= 45, "36-45",
    hr_attrition_cleaned[Age] <= 55, "46-55",
    "56+"
)
```

---

## 4. Required DAX Measures & Plain-Language Explanations

### Best Practice: Create a Dedicated `_Measures` Display Table (Optional but Clean)
On the **Home** ribbon, click **Enter data**, name the table `_Measures`, and click **Load**. Right-click `_Measures` → **New measure** for each formula below so all KPIs stay organized in one place.

---

### Measure 1: `Total Employees`
```dax
Total Employees = COUNTROWS(hr_attrition_cleaned)
```
- **Plain-Language Explanation:** Counts every row in `hr_attrition_cleaned`. Since each row represents one employee, this gives total headcount (`1,470` overall, or the filtered count when a slicer is active).

### Measure 2: `Employees Who Left`
```dax
Employees Who Left =
CALCULATE(
    [Total Employees],
    hr_attrition_cleaned[Attrition] = "Yes"
)
```
- **Plain-Language Explanation:** `CALCULATE` modifies the active filter context to count only employees whose `Attrition` column equals `"Yes"` (`237` overall).

### Measure 3: `Employees Retained`
```dax
Employees Retained =
CALCULATE(
    [Total Employees],
    hr_attrition_cleaned[Attrition] = "No"
)
```
- **Plain-Language Explanation:** Counts only employees whose `Attrition` column equals `"No"` (`1,233` overall). Notice `[Employees Who Left] + [Employees Retained] = [Total Employees]`.

### Measure 4: `Attrition Rate`
```dax
Attrition Rate =
DIVIDE(
    [Employees Who Left],
    [Total Employees],
    0
)
```
- **Plain-Language Explanation:** Divides leavers by total employees. Using `DIVIDE(..., ..., 0)` safely returns `0` instead of an error if a user selects filters with zero matching rows.

### Measure 5: `Average Monthly Income`
```dax
Average Monthly Income = AVERAGE(hr_attrition_cleaned[MonthlyIncome])
```
- **Plain-Language Explanation:** Computes the arithmetic mean of `MonthlyIncome` for whichever employees are currently selected (`$6,502.93` overall).

### Measure 6: `Average Age`
```dax
Average Age = AVERAGE(hr_attrition_cleaned[Age])
```
- **Plain-Language Explanation:** Computes the arithmetic mean of `Age` across the active filter selection (`36.92` overall).

---

### Segmented Attrition Measures (Dynamic Filter Context + Explicit DAX)

In Power BI, placing **`[Attrition Rate]`** into a bar chart or table with **`Department`**, **`JobRole`**, or **`OverTime`** on the axis automatically calculates the attrition rate for each segment. The three measures below show how to also write explicit DAX measures for department, job role, and overtime comparisons (for example, keeping a segment rate visible even inside KPI cards or `% of total attrition` calculations):

### Measure 7: `Attrition by Department`
```dax
Attrition Rate by Department =
CALCULATE(
    [Attrition Rate],
    ALLEXCEPT(hr_attrition_cleaned, hr_attrition_cleaned[Department])
)
```
- **Plain-Language Explanation:** Keeps only the active `Department` filter (ignoring other slicers if you want a pure department benchmark). For standard interactive charts where slicers should filter the department bars too, simply place `hr_attrition_cleaned[Department]` on the axis with **`[Attrition Rate]`**.
- *(Optional KPI card example for a specific department, e.g., Sales: `CALCULATE([Attrition Rate], hr_attrition_cleaned[Department] = "Sales")` → `20.63%`.)*

### Measure 8: `Attrition by Job Role`
```dax
Attrition Rate by Job Role =
CALCULATE(
    [Attrition Rate],
    ALLEXCEPT(hr_attrition_cleaned, hr_attrition_cleaned[JobRole])
)
```
- **Plain-Language Explanation:** Computes the attrition rate grouped strictly by `JobRole` (`Sales Representative` = `39.76%`, `Research Director` = `2.50%`, etc.). For interactive cross-filtering across slicers, use **`[Attrition Rate]`** directly with `hr_attrition_cleaned[JobRole]` on the visual axis.

### Measure 9: `Attrition by OverTime`
```dax
Attrition Rate OverTime Yes =
CALCULATE(
    [Attrition Rate],
    hr_attrition_cleaned[OverTime] = "Yes"
)
```
```dax
Attrition Rate OverTime No =
CALCULATE(
    [Attrition Rate],
    hr_attrition_cleaned[OverTime] = "No"
)
```
- **Plain-Language Explanation:** Calculates the exact attrition rate specifically for overtime workers (`30.53%`) and non-overtime workers (`10.44%`), making it easy to place side-by-side in KPI cards—while putting `hr_attrition_cleaned[OverTime]` on a chart axis with `[Attrition Rate]` also displays both dynamically.

---

## 5. Formatting Measures in Power BI Desktop

1. Click a measure in the **Data** pane (right sidebar) to open the **Measure tools** ribbon at the top.
2. Apply these exact formats:

| Measure | Format Setting (`Measure tools` → `Formatting`) | Decimal Places | Example Display |
| :--- | :--- | :---: | :--- |
| `Total Employees` | **Whole number** + turn **ON** comma separator (`,`) | `0` | `1,470` |
| `Employees Who Left` | **Whole number** + comma separator (`,`) | `0` | `237` |
| `Employees Retained` | **Whole number** + comma separator (`,`) | `0` | `1,233` |
| `Attrition Rate` (and segment rates) | **Percentage** (`%`) | `2` | `16.12%` |
| `Average Monthly Income` | **Currency** (`$ English (United States)`) | `2` | `$6,502.93` |
| `Average Age` | **Decimal number** | `2` | `36.92` |

---

## 6. How to Validate Power BI Totals Against `kpis.json` and P8 SQL Outputs

Before designing final visuals in P13+, create a quick **Validation Page** (temporarily or as an internal check) with **Card** visuals and three **Table** visuals (`Department`, `JobRole`, `OverTime`) and verify every single number matches [kpis.json](../reports/kpis.json) and `reports/sql_results/*.csv`:

| Check Item | Expected Benchmark (`kpis.json` & P8 SQL) | Power BI Visual / Check |
| :--- | :--- | :--- |
| **Total Employees** | `1,470` | Card with `[Total Employees]` |
| **Employees Who Left** | `237` | Card with `[Employees Who Left]` |
| **Employees Retained** | `1,233` | Card with `[Employees Retained]` |
| **Overall Attrition Rate** | `16.12%` | Card with `[Attrition Rate]` |
| **Average Monthly Income** | `$6,502.93` | Card with `[Average Monthly Income]` |
| **Average Age** | `36.92` | Card with `[Average Age]` |
| **Department Table** (`02_attrition_by_department.csv`) | `Sales`: `446` emp, `92` left, `20.63%`<br>`Human Resources`: `63` emp, `12` left, `19.05%`<br>`Research & Development`: `961` emp, `133` left, `13.84%` | Table with `Department`, `[Total Employees]`, `[Employees Who Left]`, `[Attrition Rate]` |
| **Job Role Table** (`03_attrition_by_job_role.csv`) | Top: `Sales Representative` (`39.76%`, `33/83`)<br>Bottom: `Research Director` (`2.50%`, `2/80`) | Table with `JobRole`, `[Total Employees]`, `[Employees Who Left]`, `[Attrition Rate]` |
| **OverTime Table** (`05_attrition_by_overtime.csv`) | `Yes`: `416` emp, `127` left, `30.53%`<br>`No`: `1,054` emp, `110` left, `10.44%` | Table with `OverTime`, `[Total Employees]`, `[Employees Who Left]`, `[Attrition Rate]` |
| **Age Group Check** (`04_attrition_by_age_group.csv`) | `18-25`: `35.77%` (`44/123`), `26-35`: `19.14%` (`116/606`), `36-45`: `9.19%` (`43/468`), `46-55`: `11.50%` (`26/226`), `56+`: `17.02%` (`8/47`) | Table with `[Age Group]`, `[Total Employees]`, `[Employees Who Left]`, `[Attrition Rate]` |

---

## 7. Screenshots Guidance for Project Documentation

Capture and save these 4 clean screenshots (using **Windows Snipping Tool**: `Win + Shift + S`) inside `dashboard/screenshots/` or `docs/screenshots/` for your HCL Career Shaper submission:

1. **`01_power_query_types.png` (Power Query Editor):** Show `hr_attrition_cleaned` loaded with `31 columns`, headers promoted, and clean `ABC` / `123` data-type icons visible.
2. **`02_model_view.png` (Model View):** Show the single-table data model (`hr_attrition_cleaned`) and `_Measures` table cleanly positioned with no broken relationships.
3. **`03_dax_measures_formula.png` (Report/Data View with Formula Bar):** Click one key measure (such as `Attrition Rate` or `Employees Who Left`) so the DAX formula bar and `_Measures` list in the **Data** pane are clearly readable.
4. **`04_kpi_validation_tables.png` (Validation Canvas):** Show the KPI cards (`1,470`, `237`, `1,233`, `16.12%`, `$6,502.93`, `36.92`) alongside the Department and OverTime validation tables matching `kpis.json` and SQL outputs.
