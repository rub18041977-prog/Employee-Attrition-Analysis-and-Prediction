# P5: Data Dictionary

**Project:** Employee Attrition Analysis and Prediction  
**Source Dataset:** `data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv` (`1,470` rows × `35` columns)  
**CSV Export:** [data_dictionary.csv](../reports/data_dictionary.csv)

---

## Column Definitions

| # | Column Name | Data Type | Description | Example | Validation Rule |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `Age` | `int64` | Employee's age in years. | `41` | Integer between `18` and `60` (observed), non-null, `>= 18`. |
| 2 | `Attrition` | `str` | Target variable indicating whether the employee left the company (`Yes`) or stayed (`No`). | `Yes` | Must be `'Yes'` or `'No'`, non-null. |
| 3 | `BusinessTravel` | `str` | Frequency of employee business travel. | `Travel_Rarely` | Must be one of `'Non-Travel'`, `'Travel_Rarely'`, `'Travel_Frequently'`, non-null. |
| 4 | `DailyRate` | `int64` | Daily compensation rate value recorded in the HR dataset. | `1102` | Positive integer (`102` to `1499` observed), non-null. |
| 5 | `Department` | `str` | Organizational department where the employee works. | `Sales` | Must be one of `'Sales'`, `'Research & Development'`, `'Human Resources'`, non-null. |
| 6 | `DistanceFromHome` | `int64` | Commuting distance between home and workplace (in miles/units). | `1` | Positive integer (`1` to `29` observed), non-null, `>= 1`. |
| 7 | `Education` | `int64` | Ordinal education level (`1`: Below College, `2`: College, `3`: Bachelor, `4`: Master, `5`: Doctor). | `2` | Integer in `{1, 2, 3, 4, 5}`, non-null. |
| 8 | `EducationField` | `str` | Academic field of the employee's education. | `Life Sciences` | Must be one of `'Life Sciences'`, `'Medical'`, `'Marketing'`, `'Technical Degree'`, `'Human Resources'`, `'Other'`, non-null. |
| 9 | `EmployeeCount` | `int64` | Constant headcount indicator per row (always `1`; non-informative constant). | `1` | Constant integer equal to `1`, non-null. |
| 10 | `EmployeeNumber` | `int64` | Unique numeric employee identifier (`1` to `2068` observed). | `1` | Positive unique integer across all rows, non-null. |
| 11 | `EnvironmentSatisfaction` | `int64` | Ordinal workplace environment satisfaction rating (`1`: Low, `2`: Medium, `3`: High, `4`: Very High). | `2` | Integer in `{1, 2, 3, 4}`, non-null. |
| 12 | `Gender` | `str` | Employee's gender recorded in HR system. | `Female` | Must be `'Female'` or `'Male'`, non-null. |
| 13 | `HourlyRate` | `int64` | Hourly compensation rate value recorded in the HR dataset. | `94` | Positive integer (`30` to `100` observed), non-null. |
| 14 | `JobInvolvement` | `int64` | Ordinal job involvement rating (`1`: Low, `2`: Medium, `3`: High, `4`: Very High). | `3` | Integer in `{1, 2, 3, 4}`, non-null. |
| 15 | `JobLevel` | `int64` | Ordinal job seniority level (`1` lowest to `5` highest). | `2` | Integer in `{1, 2, 3, 4, 5}`, non-null. |
| 16 | `JobRole` | `str` | Employee's specific job title/role within the company. | `Sales Executive` | Must match one of the `9` valid job role categories, non-null. |
| 17 | `JobSatisfaction` | `int64` | Ordinal overall job satisfaction rating (`1`: Low, `2`: Medium, `3`: High, `4`: Very High). | `4` | Integer in `{1, 2, 3, 4}`, non-null. |
| 18 | `MaritalStatus` | `str` | Employee's marital status. | `Single` | Must be one of `'Single'`, `'Married'`, `'Divorced'`, non-null. |
| 19 | `MonthlyIncome` | `int64` | Employee's gross monthly salary. | `5993` | Positive integer (`1009` to `19999` observed), non-null, `> 0`. |
| 20 | `MonthlyRate` | `int64` | Monthly pay rate metric recorded in the HR dataset. | `19479` | Positive integer (`2094` to `26999` observed), non-null, `> 0`. |
| 21 | `NumCompaniesWorked` | `int64` | Number of previous companies the employee has worked for. | `8` | Non-negative integer (`0` to `9` observed), non-null, `>= 0`. |
| 22 | `Over18` | `str` | Flag indicating whether employee is over 18 years old (always `'Y'`; constant column). | `Y` | Constant string equal to `'Y'`, non-null. |
| 23 | `OverTime` | `str` | Indicates whether the employee works overtime. | `Yes` | Must be `'Yes'` or `'No'`, non-null. |
| 24 | `PercentSalaryHike` | `int64` | Percentage salary increase from the last pay review. | `11` | Non-negative integer (`11` to `25` observed), non-null. |
| 25 | `PerformanceRating` | `int64` | Ordinal performance evaluation rating (`1`: Low, `2`: Good, `3`: Excellent, `4`: Outstanding; only `3` and `4` observed). | `3` | Integer in `{1, 2, 3, 4}` (observed `{3, 4}`), non-null. |
| 26 | `RelationshipSatisfaction` | `int64` | Ordinal workplace relationship satisfaction rating (`1`: Low, `2`: Medium, `3`: High, `4`: Very High). | `1` | Integer in `{1, 2, 3, 4}`, non-null. |
| 27 | `StandardHours` | `int64` | Standard working hours per period (always `80`; constant column). | `80` | Constant integer equal to `80`, non-null. |
| 28 | `StockOptionLevel` | `int64` | Employee stock option grant tier (`0` to `3`). | `0` | Integer in `{0, 1, 2, 3}`, non-null. |
| 29 | `TotalWorkingYears` | `int64` | Total cumulative years of professional work experience. | `8` | Non-negative integer (`0` to `40` observed), non-null, `>= YearsAtCompany`. |
| 30 | `TrainingTimesLastYear` | `int64` | Number of training sessions attended by the employee in the last year. | `0` | Non-negative integer (`0` to `6` observed), non-null. |
| 31 | `WorkLifeBalance` | `int64` | Ordinal work-life balance rating (`1`: Bad, `2`: Good, `3`: Better, `4`: Best). | `1` | Integer in `{1, 2, 3, 4}`, non-null. |
| 32 | `YearsAtCompany` | `int64` | Total years spent at the current company. | `6` | Non-negative integer (`0` to `40` observed), non-null, `<= TotalWorkingYears`. |
| 33 | `YearsInCurrentRole` | `int64` | Years spent in the employee's current job role. | `4` | Non-negative integer (`0` to `18` observed), non-null, `<= YearsAtCompany`. |
| 34 | `YearsSinceLastPromotion` | `int64` | Years elapsed since the employee's last promotion. | `0` | Non-negative integer (`0` to `15` observed), non-null, `<= YearsAtCompany`. |
| 35 | `YearsWithCurrManager` | `int64` | Years spent working under the current manager. | `5` | Non-negative integer (`0` to `17` observed), non-null, `<= YearsAtCompany`. |
