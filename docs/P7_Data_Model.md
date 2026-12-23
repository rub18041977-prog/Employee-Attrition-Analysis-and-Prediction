# P7: Data Model & Database Schema

**Project:** Employee Attrition Analysis and Prediction  
**Stage:** P7 — Relational Data Model  
**SQL Schema File:** [schema.sql](../sql/schema.sql)

---

## 1. Design Overview

The SQLite database schema organizes the `31` cleaned analytical attributes from `data/cleaned/hr_attrition_cleaned.csv` into **5 normalized tables**:

1. **`departments`** — Lookup table storing unique organizational departments (`Sales`, `Research & Development`, `Human Resources`).
2. **`job_roles`** — Lookup table storing unique job titles (`9` distinct roles).
3. **`employees`** — Core entity storing employee demographics, department/role assignments, work conditions (`business_travel`, `overtime`), and attrition outcome (`attrition` and `attrition_flag`).
4. **`compensation_and_tenure`** — Stores salary/rate figures, stock options, training, and career/company tenure metrics.
5. **`employee_surveys`** — Stores ordinal satisfaction, involvement, performance, and work-life balance survey ratings.

### Why `departments` and `job_roles` are Linked Independently to `employees`
Inspection of the raw dataset showed that the `Manager` job role appears across all `3` departments (`Sales`, `Research & Development`, `Human Resources`). Because `JobRole` is not strictly owned by a single `Department`, linking both lookup tables directly to `employees` avoids a false 1-to-1 hierarchy constraint.

---

## 2. Entity-Relationship (ER) Diagram

```mermaid
erDiagram
    departments ||--o{ employees : "employs"
    job_roles ||--o{ employees : "assigns role"
    employees ||--|| compensation_and_tenure : "has pay and tenure"
    employees ||--|| employee_surveys : "has survey ratings"

    departments {
        INTEGER department_id PK
        TEXT department_name UK
    }

    job_roles {
        INTEGER job_role_id PK
        TEXT job_role_name UK
    }

    employees {
        INTEGER employee_id PK
        INTEGER age
        TEXT gender
        TEXT marital_status
        INTEGER distance_from_home
        INTEGER education
        TEXT education_field
        INTEGER department_id FK
        INTEGER job_role_id FK
        INTEGER job_level
        TEXT business_travel
        TEXT overtime
        TEXT attrition
        INTEGER attrition_flag
    }

    compensation_and_tenure {
        INTEGER employee_id PK,FK
        INTEGER daily_rate
        INTEGER hourly_rate
        INTEGER monthly_income
        INTEGER monthly_rate
        INTEGER percent_salary_hike
        INTEGER stock_option_level
        INTEGER num_companies_worked
        INTEGER total_working_years
        INTEGER training_times_last_year
        INTEGER years_at_company
        INTEGER years_in_current_role
        INTEGER years_since_last_promotion
        INTEGER years_with_curr_manager
    }

    employee_surveys {
        INTEGER employee_id PK,FK
        INTEGER environment_satisfaction
        INTEGER job_involvement
        INTEGER job_satisfaction
        INTEGER performance_rating
        INTEGER relationship_satisfaction
        INTEGER work_life_balance
    }
```

---

## 3. Relationships & Cardinality

| Relationship | Cardinality | Description |
| :--- | :---: | :--- |
| `departments` → `employees` | **One-to-Many (1:N)** | Each department contains multiple employees; every employee belongs to exactly one department (`department_id`). |
| `job_roles` → `employees` | **One-to-Many (1:N)** | Each job role is held by multiple employees; every employee holds one job role (`job_role_id`). |
| `employees` → `compensation_and_tenure` | **One-to-One (1:1)** | Each employee has one corresponding compensation and tenure record sharing `employee_id` as both Primary Key and Foreign Key (`ON DELETE CASCADE`). |
| `employees` → `employee_surveys` | **One-to-One (1:1)** | Each employee has one corresponding survey rating record sharing `employee_id` as both Primary Key and Foreign Key (`ON DELETE CASCADE`). |

---

## 4. Keys, Constraints, and Indexing

- **Primary Keys:**
  - `departments.department_id`, `job_roles.job_role_id`, and `employees.employee_id` use `INTEGER PRIMARY KEY AUTOINCREMENT`.
  - `compensation_and_tenure.employee_id` and `employee_surveys.employee_id` use `employee_id` as both `PRIMARY KEY` and `FOREIGN KEY`, enforcing strict 1-to-1 integrity.
- **Uniqueness & Referential Integrity:**
  - `department_name` and `job_role_name` have `UNIQUE` constraints to prevent duplicate lookup entries.
  - `PRAGMA foreign_keys = ON;` enables SQLite foreign key enforcement across all relationships.
- **Domain & Business Logic `CHECK` Constraints:**
  - Categorical columns enforce exact allowed values (`gender`, `marital_status`, `education_field`, `business_travel`, `overtime`, `attrition`, `attrition_flag`).
  - Ordinal ratings enforce valid integer bounds (`1..5` for `education`/`job_level`, `0..3` for `stock_option_level`, `1..4` for survey scores).
  - Tenure columns enforce hierarchy consistency (`years_at_company <= total_working_years`, and role/promotion/manager tenures `<= years_at_company`).
- **Performance Indexes:**
  - `idx_employees_department`, `idx_employees_job_role`, and `idx_employees_attrition` accelerate grouping and attrition-rate queries.
