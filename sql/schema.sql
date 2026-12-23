-- P7: SQLite Database Schema for Employee Attrition Analysis and Prediction
-- Source columns align with data/cleaned/hr_attrition_cleaned.csv (31 cleaned features)

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS employee_surveys;
DROP TABLE IF EXISTS compensation_and_tenure;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS job_roles;
DROP TABLE IF EXISTS departments;

-- 1. Lookup table: Organizational Departments
CREATE TABLE departments (
    department_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    department_name TEXT    NOT NULL UNIQUE
);

-- 2. Lookup table: Job Roles
CREATE TABLE job_roles (
    job_role_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    job_role_name TEXT    NOT NULL UNIQUE
);

-- 3. Core table: Employee Profile, Work Conditions, and Attrition Outcome
CREATE TABLE employees (
    employee_id        INTEGER PRIMARY KEY AUTOINCREMENT,
    age                INTEGER NOT NULL CHECK (age >= 18),
    gender             TEXT    NOT NULL CHECK (gender IN ('Female', 'Male')),
    marital_status     TEXT    NOT NULL CHECK (marital_status IN ('Single', 'Married', 'Divorced')),
    distance_from_home INTEGER NOT NULL CHECK (distance_from_home >= 1),
    education          INTEGER NOT NULL CHECK (education BETWEEN 1 AND 5),
    education_field    TEXT    NOT NULL CHECK (
        education_field IN (
            'Life Sciences',
            'Medical',
            'Marketing',
            'Technical Degree',
            'Human Resources',
            'Other'
        )
    ),
    department_id      INTEGER NOT NULL,
    job_role_id        INTEGER NOT NULL,
    job_level          INTEGER NOT NULL CHECK (job_level BETWEEN 1 AND 5),
    business_travel    TEXT    NOT NULL CHECK (
        business_travel IN ('Non-Travel', 'Travel_Rarely', 'Travel_Frequently')
    ),
    overtime           TEXT    NOT NULL CHECK (overtime IN ('Yes', 'No')),
    attrition          TEXT    NOT NULL CHECK (attrition IN ('Yes', 'No')),
    attrition_flag     INTEGER NOT NULL CHECK (attrition_flag IN (0, 1)),
    FOREIGN KEY (department_id) REFERENCES departments (department_id),
    FOREIGN KEY (job_role_id)   REFERENCES job_roles (job_role_id)
);

-- 4. Compensation & Career Tenure Metrics (1-to-1 with employees)
CREATE TABLE compensation_and_tenure (
    employee_id                INTEGER PRIMARY KEY,
    daily_rate                 INTEGER NOT NULL CHECK (daily_rate > 0),
    hourly_rate                INTEGER NOT NULL CHECK (hourly_rate > 0),
    monthly_income             INTEGER NOT NULL CHECK (monthly_income > 0),
    monthly_rate               INTEGER NOT NULL CHECK (monthly_rate > 0),
    percent_salary_hike        INTEGER NOT NULL CHECK (percent_salary_hike >= 0),
    stock_option_level         INTEGER NOT NULL CHECK (stock_option_level BETWEEN 0 AND 3),
    num_companies_worked       INTEGER NOT NULL CHECK (num_companies_worked >= 0),
    total_working_years        INTEGER NOT NULL CHECK (total_working_years >= 0),
    training_times_last_year   INTEGER NOT NULL CHECK (training_times_last_year >= 0),
    years_at_company           INTEGER NOT NULL CHECK (years_at_company >= 0 AND years_at_company <= total_working_years),
    years_in_current_role      INTEGER NOT NULL CHECK (years_in_current_role >= 0 AND years_in_current_role <= years_at_company),
    years_since_last_promotion INTEGER NOT NULL CHECK (years_since_last_promotion >= 0 AND years_since_last_promotion <= years_at_company),
    years_with_curr_manager    INTEGER NOT NULL CHECK (years_with_curr_manager >= 0 AND years_with_curr_manager <= years_at_company),
    FOREIGN KEY (employee_id) REFERENCES employees (employee_id) ON DELETE CASCADE
);

-- 5. Satisfaction, Involvement, and Performance Ratings (1-to-1 with employees)
CREATE TABLE employee_surveys (
    employee_id               INTEGER PRIMARY KEY,
    environment_satisfaction  INTEGER NOT NULL CHECK (environment_satisfaction BETWEEN 1 AND 4),
    job_involvement           INTEGER NOT NULL CHECK (job_involvement BETWEEN 1 AND 4),
    job_satisfaction          INTEGER NOT NULL CHECK (job_satisfaction BETWEEN 1 AND 4),
    performance_rating        INTEGER NOT NULL CHECK (performance_rating BETWEEN 1 AND 4),
    relationship_satisfaction INTEGER NOT NULL CHECK (relationship_satisfaction BETWEEN 1 AND 4),
    work_life_balance         INTEGER NOT NULL CHECK (work_life_balance BETWEEN 1 AND 4),
    FOREIGN KEY (employee_id) REFERENCES employees (employee_id) ON DELETE CASCADE
);

-- Indexes to optimize frequent HR analytical queries
CREATE INDEX idx_employees_department ON employees (department_id);
CREATE INDEX idx_employees_job_role   ON employees (job_role_id);
CREATE INDEX idx_employees_attrition  ON employees (attrition_flag);
