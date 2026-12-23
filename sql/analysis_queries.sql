-- P8.2: Business-Focused SQL Analysis Queries (SQLite)
-- Database: data/employee_attrition.db (schema defined in sql/schema.sql)

-- === QUERY 1: 01_overall_attrition | Overall Employee Count, Attrition Count, and Attrition Rate ===
SELECT
    COUNT(*) AS total_employees,
    SUM(attrition_flag) AS attrition_count,
    COUNT(*) - SUM(attrition_flag) AS retained_count,
    ROUND(100.0 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM employees;

-- === QUERY 2: 02_attrition_by_department | Attrition Rate by Department ===
SELECT
    d.department_name,
    COUNT(*) AS total_employees,
    SUM(e.attrition_flag) AS attrition_count,
    ROUND(100.0 * SUM(e.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct,
    ROUND(
        100.0 * SUM(e.attrition_flag) / (SELECT SUM(attrition_flag) FROM employees),
        2
    ) AS share_of_total_attrition_pct
FROM employees AS e
INNER JOIN departments AS d
    ON e.department_id = d.department_id
GROUP BY d.department_id, d.department_name
ORDER BY attrition_rate_pct DESC, attrition_count DESC;

-- === QUERY 3: 03_attrition_by_job_role | Attrition Rate by Job Role ===
SELECT
    jr.job_role_name,
    COUNT(*) AS total_employees,
    SUM(e.attrition_flag) AS attrition_count,
    ROUND(100.0 * SUM(e.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct,
    ROUND(
        100.0 * SUM(e.attrition_flag) / (SELECT SUM(attrition_flag) FROM employees),
        2
    ) AS share_of_total_attrition_pct
FROM employees AS e
INNER JOIN job_roles AS jr
    ON e.job_role_id = jr.job_role_id
GROUP BY jr.job_role_id, jr.job_role_name
ORDER BY attrition_rate_pct DESC, attrition_count DESC;

-- === QUERY 4: 04_attrition_by_age_group | Attrition Rate by Age Group ===
SELECT
    age_group,
    COUNT(*) AS total_employees,
    SUM(attrition_flag) AS attrition_count,
    ROUND(100.0 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM (
    SELECT
        attrition_flag,
        CASE
            WHEN age BETWEEN 18 AND 25 THEN '18-25'
            WHEN age BETWEEN 26 AND 35 THEN '26-35'
            WHEN age BETWEEN 36 AND 45 THEN '36-45'
            WHEN age BETWEEN 46 AND 55 THEN '46-55'
            ELSE '56+'
        END AS age_group
    FROM employees
) AS grouped_ages
GROUP BY age_group
ORDER BY
    CASE age_group
        WHEN '18-25' THEN 1
        WHEN '26-35' THEN 2
        WHEN '36-45' THEN 3
        WHEN '46-55' THEN 4
        ELSE 5
    END;

-- === QUERY 5: 05_attrition_by_overtime | Attrition Comparison by OverTime Status ===
SELECT
    overtime,
    COUNT(*) AS total_employees,
    SUM(attrition_flag) AS attrition_count,
    COUNT(*) - SUM(attrition_flag) AS retained_count,
    ROUND(100.0 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY overtime
ORDER BY attrition_rate_pct DESC;

-- === QUERY 6: 06_income_and_satisfaction_by_attrition | Average Monthly Income and Job Satisfaction by Attrition ===
SELECT
    e.attrition,
    COUNT(*) AS total_employees,
    ROUND(AVG(c.monthly_income), 2) AS avg_monthly_income,
    MIN(c.monthly_income) AS min_monthly_income,
    MAX(c.monthly_income) AS max_monthly_income,
    ROUND(AVG(s.job_satisfaction), 2) AS avg_job_satisfaction,
    ROUND(AVG(s.environment_satisfaction), 2) AS avg_environment_satisfaction,
    ROUND(AVG(s.work_life_balance), 2) AS avg_work_life_balance
FROM employees AS e
INNER JOIN compensation_and_tenure AS c
    ON e.employee_id = c.employee_id
INNER JOIN employee_surveys AS s
    ON e.employee_id = s.employee_id
GROUP BY e.attrition
ORDER BY e.attrition DESC;

-- === QUERY 7: 07_attrition_by_years_since_promotion | Attrition by Years Since Last Promotion ===
SELECT
    promotion_group,
    COUNT(*) AS total_employees,
    SUM(attrition_flag) AS attrition_count,
    ROUND(100.0 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_rate_pct,
    ROUND(AVG(monthly_income), 2) AS avg_monthly_income
FROM (
    SELECT
        e.attrition_flag,
        c.monthly_income,
        CASE
            WHEN c.years_since_last_promotion = 0 THEN '0 years'
            WHEN c.years_since_last_promotion BETWEEN 1 AND 2 THEN '1-2 years'
            WHEN c.years_since_last_promotion BETWEEN 3 AND 5 THEN '3-5 years'
            ELSE '6+ years'
        END AS promotion_group
    FROM employees AS e
    INNER JOIN compensation_and_tenure AS c
        ON e.employee_id = c.employee_id
) AS promo_buckets
GROUP BY promotion_group
ORDER BY
    CASE promotion_group
        WHEN '0 years' THEN 1
        WHEN '1-2 years' THEN 2
        WHEN '3-5 years' THEN 3
        ELSE 4
    END;
