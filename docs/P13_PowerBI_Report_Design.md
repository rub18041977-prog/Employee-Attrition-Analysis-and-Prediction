# P13: Power BI Report Design & Implementation Guide

**Project:** Employee Attrition Analysis and Prediction  
**Stage:** P13 — 3-Page Power BI Report Design  
**Prerequisites:** [P12_PowerBI_Data_Model.md](P12_PowerBI_Data_Model.md) (`hr_attrition_cleaned` table + `_Measures` loaded in Power BI Desktop)  
**Target Output File (Saved Manually in Power BI Desktop):** `dashboard/Employee_Attrition_Dashboard.pbix`

---

## 1. Visual Theme, Layout, Colors, and Typography

Before building visuals, apply a consistent, executive-ready visual standard across all three report pages:

| Design Element | Recommended Setting in Power BI Desktop |
| :--- | :--- |
| **Page Size** | **Format your report page** → **Canvas settings** → **Type: 16:9** (`1280 × 720 px`) |
| **Canvas Background** | `#F4F6F9` (Light cool gray), **Transparency: 0%** |
| **Card / Visual Background** | `#FFFFFF` (White) with **Visual border: On**, color `#DCE1E7`, **Rounded corners: 8 px** |
| **Primary Brand / Header Color** | `#1F3A5F` (Deep Navy) for page title banners & navigation bar |
| **Retained (`No`) / Neutral Color** | `#4C72B0` (Steel Blue) |
| **Attrition (`Yes`) / High-Risk Color** | `#C44E52` (Coral Red) |
| **Secondary Accent Color** | `#DD8452` (Warm Amber) for mid-risk highlights |
| **Fonts** | **Page Titles:** `Segoe UI Semibold`, `18–20 pt`, `#FFFFFF` (on Navy banner) or `#1F3A5F`<br>**Visual Titles:** `Segoe UI Semibold`, `12 pt`, `#1F3A5F`<br>**KPI Card Values:** `DIN` or `Segoe UI Bold`, `26–28 pt`, `#1F3A5F`<br>**Axis / Data Labels:** `Segoe UI`, `9–10 pt`, `#4A5568` |

---

## 2. Optional Supporting Columns & Measures for Page 3

In addition to the `9` core measures and `Age Group` column created in [P12_PowerBI_Data_Model.md](P12_PowerBI_Data_Model.md), add the following simple items so Page 3 displays exact career-growth and satisfaction comparisons:

### 2.1 Calculated Column: `Promotion Group` (Matches P8 SQL Query 7)
In **Data view** → `hr_attrition_cleaned` → **New column**:
```dax
Promotion Group =
SWITCH(
    TRUE(),
    hr_attrition_cleaned[YearsSinceLastPromotion] = 0, "0 years",
    hr_attrition_cleaned[YearsSinceLastPromotion] <= 2, "1-2 years",
    hr_attrition_cleaned[YearsSinceLastPromotion] <= 5, "3-5 years",
    "6+ years"
)
```

### 2.2 Helper Average Measures (in `_Measures`)
```dax
Avg Job Satisfaction = AVERAGE(hr_attrition_cleaned[JobSatisfaction])
Avg Environment Satisfaction = AVERAGE(hr_attrition_cleaned[EnvironmentSatisfaction])
Avg Work-Life Balance = AVERAGE(hr_attrition_cleaned[WorkLifeBalance])
Avg Years at Company = AVERAGE(hr_attrition_cleaned[YearsAtCompany])
Avg Years in Current Role = AVERAGE(hr_attrition_cleaned[YearsInCurrentRole])
```
Format all five as **Decimal number** with `2` decimal places.

---

## 3. Page-by-Page Click-by-Click Build Instructions

### PAGE 1: Executive Overview

Rename `Page 1` (double-click the bottom page tab) to **`Executive Overview`**.

#### Layout Grid (Top to Bottom)
- **Header Banner (Top 65 px):** Full-width rectangle (`#1F3A5F`) with a **Text box**: *"Employee Attrition Analysis — Executive Overview"* + subtitle *"IBM HR Analytics Employee Attrition & Performance Dataset (n = 1,470)"*. Reserve the right side of the header for the Page Navigator (Section 5).
- **Row 1 — 4 KPI Cards (Equal widths across top):**
  1. **Card 1 (`Total Employees`):**
     - Click **Visualizations** → **Card** (new or classic).
     - Drag `_Measures[Total Employees]` into **Fields**.
     - Format **Callout value**: `28 pt` Bold; **Category label**: `"Total Employees"`.
     - Expected display: **`1,470`**.
  2. **Card 2 (`Employees Who Left`):**
     - Add **Card** → drag `_Measures[Employees Who Left]`.
     - Format Callout value color to `#C44E52` (Coral Red).
     - Expected display: **`237`**.
  3. **Card 3 (`Employees Retained`):**
     - Add **Card** → drag `_Measures[Employees Retained]`.
     - Format Callout value color to `#4C72B0` (Steel Blue).
     - Expected display: **`1,233`**.
  4. **Card 4 (`Overall Attrition Rate`):**
     - Add **Card** → drag `_Measures[Attrition Rate]`.
     - Format Callout value color to `#C44E52`.
     - Expected display: **`16.12%`**.

- **Row 2 — 3 Analytical Visuals (3-column layout):**
  1. **Visual 1.1 — Overall Attrition Distribution (Left, 30% width):**
     - Select **Donut chart**.
     - **Legend:** `hr_attrition_cleaned[Attrition]`
     - **Values:** `_Measures[Total Employees]`
     - **Format your visual → Slices:** Set `No` = `#4C72B0`, `Yes` = `#C44E52`.
     - **Detail labels:** Label contents = `Data value, Percent of total` (`1,233 / 83.88%` and `237 / 16.12%`).
     - **Title:** `"Overall Attrition Distribution"`.
  2. **Visual 1.2 — Department-Wise Attrition (Center, 40% width):**
     - Select **Clustered column chart**.
     - **X-axis:** `hr_attrition_cleaned[Department]`
     - **Y-axis:** `_Measures[Attrition Rate]`
     - **Tooltips:** Add `_Measures[Total Employees]` and `_Measures[Employees Who Left]`.
     - **Data labels:** Turn **On** (2 decimals).
     - **Sort:** Click `...` (More options on visual) → **Sort axis** → **`Attrition Rate`** → **Sort descending**.
     - **Title:** `"Attrition Rate by Department (%)"`.
     - Expected values: `Sales` (`20.63%`), `Human Resources` (`19.05%`), `Research & Development` (`13.84%`).
  3. **Visual 1.3 — Monthly Income Comparison (Right, 30% width):**
     - Select **Clustered column chart**.
     - **X-axis:** `hr_attrition_cleaned[Attrition]`
     - **Y-axis:** `_Measures[Average Monthly Income]`
     - **Bars:** Color `No` = `#4C72B0`, `Yes` = `#C44E52` (or enable conditional color by `Attrition`).
     - **Data labels:** Turn **On** (Currency `$`, 2 decimals or `$4,787.09` vs. `$6,832.74`).
     - **Title:** `"Average Monthly Income: Stayed vs. Left"`.

---

### PAGE 2: Workforce & Attrition Analysis

Click **`+`** at the bottom to add a new page and rename it **`Workforce & Attrition`**.

#### Layout Grid
- **Left Slicer Panel (20% width, vertical stack):**
  Add 5 **Slicer** visuals stacked cleanly inside a white container panel:
  1. `Department` (`hr_attrition_cleaned[Department]`) → Slicer settings: **Vertical list** (with **Select all** option enabled).
  2. `OverTime` (`hr_attrition_cleaned[OverTime]`) → Slicer settings: **Tile** (`Yes` / `No` buttons for quick clicking).
  3. `Gender` (`hr_attrition_cleaned[Gender]`) → Slicer settings: **Tile** (`Female` / `Male`).
  4. `Age Group` (`hr_attrition_cleaned[Age Group]`) → Slicer settings: **Dropdown** (or Vertical list).
  5. `Job Role` (`hr_attrition_cleaned[JobRole]`) → Slicer settings: **Dropdown** (saves vertical space for 9 roles).
  *(Tip: Add a **Clear all slicers** button via **Insert → Buttons → Clear all slicers** at the top of the slicer panel.)*

- **Main Visual Area (80% width, 2 rows of charts):**
  - **Row 1 (2 charts):**
    1. **Visual 2.1 — Attrition by Department:**
       - **Clustered bar chart** | **Y-axis:** `Department` | **X-axis:** `_Measures[Attrition Rate]` | **Tooltips:** `Total Employees`, `Employees Who Left`.
       - Turn on **Data labels**; sort descending by `Attrition Rate`.
    2. **Visual 2.2 — Attrition by Overtime:**
       - **Clustered column chart** | **X-axis:** `OverTime` | **Y-axis:** `_Measures[Attrition Rate]` | **Tooltips:** `Total Employees`, `Employees Who Left`.
       - Color `Yes` = `#C44E52`, `No` = `#4C72B0`.
       - Expected baseline values: `Yes` (`30.53%`), `No` (`10.44%`).
  - **Row 2 (3 charts):**
    3. **Visual 2.3 — Attrition by Job Role (45% width):**
       - **Clustered bar chart** | **Y-axis:** `JobRole` | **X-axis:** `_Measures[Attrition Rate]` | **Tooltips:** `Total Employees`, `Employees Who Left`.
       - Sort descending (`Sales Representative` `39.76%` down to `Research Director` `2.50%`).
    4. **Visual 2.4 — Attrition by Age Group (30% width):**
       - **Clustered column chart** | **X-axis:** `Age Group` | **Y-axis:** `_Measures[Attrition Rate]` | **Tooltips:** `Total Employees`, `Employees Who Left`.
       - Sort ascending alphabetically by `Age Group` (`18-25` → `56+`).
       - Expected values: `18-25` (`35.77%`), `26-35` (`19.14%`), `36-45` (`9.19%`), `46-55` (`11.50%`), `56+` (`17.02%`).
    5. **Visual 2.5 — Attrition by Gender (25% width):**
       - **Clustered column chart** | **X-axis:** `Gender` | **Y-axis:** `_Measures[Attrition Rate]` | **Tooltips:** `Total Employees`, `Employees Who Left`.
       - Expected values: `Male` (`17.01%`), `Female` (`14.80%`). *(Add subtle subtitle: "Not statistically significant in Chi-Square test, p = 0.291".)*

---

### PAGE 3: Attrition Drivers & Insights

Add a third page and rename it **`Drivers & Insights`**.

#### Layout Grid (2 Rows × 2 Columns)
1. **Top-Left — Top 5 Statistically Significant Factors (from P9):**
   - Click **Home → Enter data** to create a small static reference table named `P9_Top_Drivers` containing the verified P9 results:
     - `1 | OverTime | Chi-Square | 0.2441 | 8.16e-21`
     - `2 | JobRole | Chi-Square | 0.2421 | 2.75e-15`
     - `3 | JobLevel | Chi-Square | 0.2221 | 6.63e-15`
     - `4 | StockOptionLevel | Chi-Square | 0.2030 | 4.38e-13`
     - `5 | MaritalStatus | Chi-Square | 0.1772 | 9.46e-11`
   - Add a **Clustered bar chart** (or **Table** visual): **Y-axis:** `P9_Top_Drivers[Factor]` (sorted by Rank / Effect Size descending), **X-axis:** `Cramers_V`, with **Data labels: On**.
   - Title: `"Top 5 Attrition Drivers (P9 Chi-Square Effect Size)"`.

2. **Top-Right — Income & Satisfaction Comparison (Left vs. Stayed):**
   - Add a **Matrix** or **Table** visual:
     - **Rows / Columns:** `hr_attrition_cleaned[Attrition]` (`Yes` and `No`)
     - **Values:** `_Measures[Total Employees]`, `_Measures[Average Monthly Income]`, `_Measures[Avg Job Satisfaction]`, `_Measures[Avg Environment Satisfaction]`, `_Measures[Avg Work-Life Balance]`.
   - Title: `"Compensation & Satisfaction Comparison (Left vs. Stayed)"`.
   - Expected values (matching P8 SQL Query 6):
     - `Yes` (`237`): `$4,787.09` | Job Sat `2.47` | Env Sat `2.46` | WLB `2.66`
     - `No` (`1,233`): `$6,832.74` | Job Sat `2.78` | Env Sat `2.77` | WLB `2.78`

3. **Bottom-Left — Career Growth Indicators:**
   - Add a **Line and clustered column chart** (or **Clustered column chart**):
     - **X-axis:** `hr_attrition_cleaned[Promotion Group]` (`0 years`, `1-2 years`, `3-5 years`, `6+ years`)
     - **Column Y-axis:** `_Measures[Attrition Rate]`
     - **Tooltips / Secondary cards:** `_Measures[Avg Years at Company]` (`5.13` Left vs. `7.37` Stayed) and `_Measures[Avg Years in Current Role]` (`2.90` Left vs. `4.48` Stayed).
   - Title: `"Attrition Rate by Years Since Last Promotion"`.
   - Expected values (matching P8 SQL Query 7): `0 years` (`18.93%`), `1-2 years` (`14.73%`), `3-5 years` (`10.13%`), `6+ years` (`16.28%`).

4. **Bottom-Right — Three Evidence-Based HR Retention Recommendations:**
   - Insert a **Text box** (styled inside a white card with `#1F3A5F` header) containing these exact three data-backed recommendations:
     1. **Manage Overtime Workloads:** Overtime employees leave at **`30.53%`** vs. **`10.44%`** for non-overtime staff (`OverTime` is the `#1` statistical driver, Cramér's $V = 0.2441$). Audit overtime allocation in `Sales` and `Laboratory Technician` teams.
     2. **Targeted Early-Career & High-Risk Role Retention:** `Sales Representative` (`39.76%` attrition) and employees aged `18-25` (`35.77%` attrition) show peak turnover, and leavers averaged only `2.90` years in their current role (vs. `4.48`). Strengthen onboarding, mentoring, and role-progression check-ins.
     3. **Review Junior Pay, Equity & Long-Tenure Promotions:** Leavers earned `$4,787.09` vs. `$6,832.74` on average, `JobLevel` (`V = 0.2221`) and `StockOptionLevel` (`V = 0.2030`) rank in the top 4 drivers, and attrition rises back to `16.28%` at `6+ years` without promotion. Review entry-level pay bands, stock/bonus eligibility, and promotion pathways.

---

## 4. Interactivity: Slicers, Cross-Filtering, and Drill-Through

### 4.1 Slicers
- To keep slicers synchronized across **Page 1** and **Page 2** if desired, open **View → Sync slicers**, select a slicer (e.g., `Department`), and check the **Sync** boxes for the pages that should share that filter.

### 4.2 Cross-Filtering vs. Cross-Highlighting (`Edit interactions`)
- By default, clicking a bar on a Power BI chart *cross-highlights* other charts (dimming unselected segments). For cleaner percentage comparisons:
  1. Select a chart (e.g., *Attrition Rate by Department*).
  2. Click **Format → Edit interactions**.
  3. On neighboring percentage charts (like *Attrition by Job Role*), click the **Filter** icon (funnel) instead of **Highlight** (pie-slice), so bars dynamically rescale to the selected department!
  4. On KPI cards, ensure **Filter** is active. Click **Edit interactions** again to exit edit mode.

### 4.3 Drill-Through Page (Optional Deep-Dive)
1. Create a hidden detail page named **`Segment Detail`**.
2. In the **Visualizations** pane → **Drill through** section, drag `hr_attrition_cleaned[JobRole]` and `hr_attrition_cleaned[Department]` into **Add drill-through fields here**.
3. Power BI automatically adds a **Back arrow** button on the page.
4. Add a **Table** visual showing `Age`, `Gender`, `OverTime`, `MonthlyIncome`, `JobLevel`, `JobSatisfaction`, `YearsAtCompany`, `YearsSinceLastPromotion`, and `Attrition`.
5. Now right-clicking any bar on Page 1 or Page 2 (such as `Sales Representative`) lets HR choose **Drill through → Segment Detail** to inspect the underlying employee rows!

---

## 5. Adding Page Navigation

Use Power BI's native **Page navigator** so users can switch between all three pages cleanly:

1. On **Page 1 (`Executive Overview`)**, click **Insert → Buttons → Navigator → Page navigator**.
2. Drag the horizontal navigation bar into the top-right header banner.
3. In **Format navigator**:
   - **Pages → Show:** Exclude hidden drill-through pages (`Show hidden pages = Off`).
   - **Style → Fill:** `#2B4C7E` (Default), `#DD8452` or `#FFFFFF` with `#1F3A5F` bold text (Selected state) so the active page stands out clearly.
   - **Shape:** Rounded rectangle (`4 px` radius).
4. Copy (`Ctrl + C`) the configured Page navigator and paste (`Ctrl + V`) it into the exact same top-right coordinates on **Page 2** and **Page 3**.

---

## 6. Saving the Final Power BI File

1. Verify all 3 report pages load cleanly with no broken visuals or `(Blank)` labels.
2. Click **File → Save as**.
3. Save inside the project's `dashboard/` directory as:
   ```text
   dashboard/Employee_Attrition_Dashboard.pbix
   ```

---

## 7. Validation Against P8 SQL and P9 `kpis.json`

Before capturing final screenshots, clear all slicers and verify that every displayed Power BI value matches [kpis.json](../reports/kpis.json) and `reports/sql_results/*.csv`:

| Page | Visual / Metric | Expected Value (`kpis.json` / P8 SQL) | Matches? |
| :---: | :--- | :--- | :---: |
| **Page 1** | Total Employees / Left / Retained / Rate | `1,470` / `237` / `1,233` / `16.12%` | [ ] |
| **Page 1** | Average Monthly Income (Left vs. Stayed) | `$4,787.09` vs. `$6,832.74` | [ ] |
| **Page 2** | Department Attrition Rates | `Sales`: `20.63%`, `HR`: `19.05%`, `R&D`: `13.84%` | [ ] |
| **Page 2** | Job Role Top & Bottom Rates | `Sales Rep`: `39.76%` \| `Research Director`: `2.50%` | [ ] |
| **Page 2** | Age Group Rates | `18-25`: `35.77%`, `26-35`: `19.14%`, `36-45`: `9.19%`, `46-55`: `11.50%`, `56+`: `17.02%` | [ ] |
| **Page 2** | Gender Rates | `Male`: `17.01%`, `Female`: `14.80%` | [ ] |
| **Page 2** | OverTime Rates | `Yes`: `30.53%`, `No`: `10.44%` | [ ] |
| **Page 3** | Promotion Group Rates | `0 yrs`: `18.93%`, `1-2 yrs`: `14.73%`, `3-5 yrs`: `10.13%`, `6+ yrs`: `16.28%` | [ ] |

---

## 8. Screenshot Guidance for All Three Pages

Capture full-window screenshots (`Win + Shift + S` or **Export → PDF** / full-screen **View → Fit to page**) and save them under `dashboard/screenshots/` for your final report and presentation:

1. **`05_page1_executive_overview.png`:** Capture Page 1 with all slicers cleared so the 4 KPI cards (`1,470`, `237`, `1,233`, `16.12%`), donut chart, department column chart, and income comparison chart are crisp and legible.
2. **`06_page2_workforce_analysis.png`:** Capture Page 2 showing the 5 slicers on the left and all 5 segmented charts (`Department`, `OverTime`, `JobRole`, `Age Group`, `Gender`). *(Tip: capture a second screenshot `06b_page2_overtime_filtered.png` with `OverTime = Yes` selected to prove interactive cross-filtering works!)*
3. **`07_page3_drivers_insights.png`:** Capture Page 3 showing the P9 Top 5 Factors chart, the Compensation & Satisfaction table, the Promotion Group career-growth chart, and the 3 HR retention recommendations text box.
