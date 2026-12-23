"""Load the cleaned HR attrition dataset into a normalized SQLite database (P8.1).

Reads ``sql/schema.sql`` and ``data/cleaned/hr_attrition_cleaned.csv``,
recreates the 5 normalized tables inside ``data/employee_attrition.db``,
inserts all employee records while preserving foreign-key integrity, and
verifies row counts. Re-running this script resets and reloads the tables so
duplicate records are never created.
"""

from pathlib import Path
import sqlite3
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = PROJECT_ROOT / "sql" / "schema.sql"
CLEANED_CSV_PATH = PROJECT_ROOT / "data" / "cleaned" / "hr_attrition_cleaned.csv"
DB_PATH = PROJECT_ROOT / "data" / "employee_attrition.db"


def load_inputs(schema_path: Path, csv_path: Path) -> tuple[str, pd.DataFrame]:
    """Read the SQL schema text and cleaned analytical CSV file."""
    if not schema_path.exists():
        raise FileNotFoundError(f"Schema file not found: {schema_path}")
    if not csv_path.exists():
        raise FileNotFoundError(f"Cleaned dataset not found: {csv_path}")

    schema_sql = schema_path.read_text(encoding="utf-8")
    df = pd.read_csv(csv_path)
    return schema_sql, df


def populate_database(conn: sqlite3.Connection, schema_sql: str, df: pd.DataFrame) -> dict[str, int]:
    """Execute schema DDL and insert lookup + employee records cleanly."""
    # Enforce SQLite foreign-key constraints on every connection.
    conn.execute("PRAGMA foreign_keys = ON;")

    # schema.sql starts with DROP TABLE IF EXISTS statements so re-running
    # rebuilds a clean database without duplicate rows.
    conn.executescript(schema_sql)

    with conn:
        # 1. Insert unique lookup values into departments and job_roles
        departments = sorted(df["Department"].unique().tolist())
        job_roles = sorted(df["JobRole"].unique().tolist())

        conn.executemany(
            "INSERT INTO departments (department_name) VALUES (?);",
            [(dept,) for dept in departments],
        )
        conn.executemany(
            "INSERT INTO job_roles (job_role_name) VALUES (?);",
            [(role,) for role in job_roles],
        )

        # Build name -> primary key maps for foreign-key inserts
        dept_map = dict(
            conn.execute("SELECT department_name, department_id FROM departments;").fetchall()
        )
        role_map = dict(
            conn.execute("SELECT job_role_name, job_role_id FROM job_roles;").fetchall()
        )

        # 2. Insert each employee and linked 1-to-1 compensation/survey records
        for _, row in df.iterrows():
            attrition_text = str(row["Attrition"])
            attrition_flag = 1 if attrition_text == "Yes" else 0

            cursor = conn.execute(
                """
                INSERT INTO employees (
                    age, gender, marital_status, distance_from_home,
                    education, education_field, department_id, job_role_id,
                    job_level, business_travel, overtime, attrition, attrition_flag
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    int(row["Age"]),
                    str(row["Gender"]),
                    str(row["MaritalStatus"]),
                    int(row["DistanceFromHome"]),
                    int(row["Education"]),
                    str(row["EducationField"]),
                    dept_map[str(row["Department"])],
                    role_map[str(row["JobRole"])],
                    int(row["JobLevel"]),
                    str(row["BusinessTravel"]),
                    str(row["OverTime"]),
                    attrition_text,
                    attrition_flag,
                ),
            )
            employee_id = cursor.lastrowid

            conn.execute(
                """
                INSERT INTO compensation_and_tenure (
                    employee_id, daily_rate, hourly_rate, monthly_income,
                    monthly_rate, percent_salary_hike, stock_option_level,
                    num_companies_worked, total_working_years, training_times_last_year,
                    years_at_company, years_in_current_role,
                    years_since_last_promotion, years_with_curr_manager
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    employee_id,
                    int(row["DailyRate"]),
                    int(row["HourlyRate"]),
                    int(row["MonthlyIncome"]),
                    int(row["MonthlyRate"]),
                    int(row["PercentSalaryHike"]),
                    int(row["StockOptionLevel"]),
                    int(row["NumCompaniesWorked"]),
                    int(row["TotalWorkingYears"]),
                    int(row["TrainingTimesLastYear"]),
                    int(row["YearsAtCompany"]),
                    int(row["YearsInCurrentRole"]),
                    int(row["YearsSinceLastPromotion"]),
                    int(row["YearsWithCurrManager"]),
                ),
            )

            conn.execute(
                """
                INSERT INTO employee_surveys (
                    employee_id, environment_satisfaction, job_involvement,
                    job_satisfaction, performance_rating,
                    relationship_satisfaction, work_life_balance
                ) VALUES (?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    employee_id,
                    int(row["EnvironmentSatisfaction"]),
                    int(row["JobInvolvement"]),
                    int(row["JobSatisfaction"]),
                    int(row["PerformanceRating"]),
                    int(row["RelationshipSatisfaction"]),
                    int(row["WorkLifeBalance"]),
                ),
            )

    tables = [
        "departments",
        "job_roles",
        "employees",
        "compensation_and_tenure",
        "employee_surveys",
    ]
    return {
        table: conn.execute(f"SELECT COUNT(*) FROM {table};").fetchone()[0]
        for table in tables
    }


def main() -> None:
    """Create and populate data/employee_attrition.db safely."""
    try:
        schema_sql, df = load_inputs(SCHEMA_PATH, CLEANED_CSV_PATH)
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)

        with sqlite3.connect(DB_PATH) as conn:
            table_counts = populate_database(conn, schema_sql, df)

        print(f"Database ready at: {DB_PATH}")
        for table, count in table_counts.items():
            print(f"  - {table}: {count} rows")

        if table_counts["employees"] != len(df):
            raise RuntimeError(
                f"Row count mismatch: expected {len(df)}, got {table_counts['employees']}."
            )
    except (FileNotFoundError, sqlite3.Error, ValueError, RuntimeError) as exc:
        print(f"ERROR while loading database: {exc}")
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
