"""Execute SQL analysis queries against SQLite and export results (P8.3).

Parses all queries from ``sql/analysis_queries.sql``, runs them against
``data/employee_attrition.db``, exports each query result to
``reports/sql_results/<query_name>.csv``, verifies SQL totals against the
cleaned dataset (``data/cleaned/hr_attrition_cleaned.csv``), and writes a
combined markdown report at ``reports/sql_analysis_summary.md``.
"""

from pathlib import Path
import re
import sqlite3
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "employee_attrition.db"
CLEANED_CSV_PATH = PROJECT_ROOT / "data" / "cleaned" / "hr_attrition_cleaned.csv"
QUERIES_PATH = PROJECT_ROOT / "sql" / "analysis_queries.sql"
RESULTS_DIR = PROJECT_ROOT / "reports" / "sql_results"
SUMMARY_PATH = PROJECT_ROOT / "reports" / "sql_analysis_summary.md"

HEADER_PATTERN = re.compile(
    r"^--\s*===\s*QUERY\s+\d+:\s*([a-zA-Z0-9_]+)\s*\|\s*(.+?)\s*===\s*$"
)


def parse_sql_queries(sql_path: Path) -> list[dict[str, str]]:
    """Split analysis_queries.sql into named SQL statements using header comments."""
    if not sql_path.exists():
        raise FileNotFoundError(f"SQL queries file not found: {sql_path}")

    queries: list[dict[str, str]] = []
    current_name: str | None = None
    current_title: str | None = None
    buffer: list[str] = []

    for line in sql_path.read_text(encoding="utf-8").splitlines():
        match = HEADER_PATTERN.match(line.strip())
        if match:
            if current_name and buffer:
                sql_text = "\n".join(buffer).strip()
                if sql_text:
                    queries.append(
                        {"name": current_name, "title": current_title or current_name, "sql": sql_text}
                    )
            current_name = match.group(1)
            current_title = match.group(2)
            buffer = []
        elif current_name is not None:
            buffer.append(line)

    if current_name and buffer:
        sql_text = "\n".join(buffer).strip()
        if sql_text:
            queries.append(
                {"name": current_name, "title": current_title or current_name, "sql": sql_text}
            )

    if not queries:
        raise ValueError(f"No queries parsed from {sql_path}")
    return queries


def verify_totals(
    results: dict[str, pd.DataFrame], cleaned_df: pd.DataFrame
) -> list[str]:
    """Verify SQL employee and attrition totals match the cleaned CSV dataset."""
    expected_total = len(cleaned_df)
    expected_attrition = int((cleaned_df["Attrition"] == "Yes").sum())
    expected_retained = int((cleaned_df["Attrition"] == "No").sum())

    checks: list[str] = []

    # Check Query 1 overall totals
    q1 = results["01_overall_attrition"].iloc[0]
    sql_total = int(q1["total_employees"])
    sql_attrition = int(q1["attrition_count"])
    sql_retained = int(q1["retained_count"])

    if sql_total != expected_total:
        raise AssertionError(f"Employee total mismatch: SQL={sql_total}, CSV={expected_total}")
    if sql_attrition != expected_attrition:
        raise AssertionError(
            f"Attrition total mismatch: SQL={sql_attrition}, CSV={expected_attrition}"
        )
    if sql_retained != expected_retained:
        raise AssertionError(
            f"Retained total mismatch: SQL={sql_retained}, CSV={expected_retained}"
        )

    checks.append(
        f"Overall SQL vs CSV: total_employees={sql_total} (expected {expected_total}), "
        f"attrition_count={sql_attrition} (expected {expected_attrition}), "
        f"retained_count={sql_retained} (expected {expected_retained}) -> PASS"
    )

    # Check every grouped query sums back to total_employees and attrition_count
    for name, df_res in results.items():
        if name == "01_overall_attrition":
            continue
        group_emp_sum = int(df_res["total_employees"].sum())
        if group_emp_sum != expected_total:
            raise AssertionError(
                f"Grouped employee sum mismatch in {name}: {group_emp_sum} != {expected_total}"
            )
        if "attrition_count" in df_res.columns:
            group_attr_sum = int(df_res["attrition_count"].sum())
            if group_attr_sum != expected_attrition:
                raise AssertionError(
                    f"Grouped attrition sum mismatch in {name}: {group_attr_sum} != {expected_attrition}"
                )
            checks.append(
                f"{name}: sum(total_employees)={group_emp_sum}, "
                f"sum(attrition_count)={group_attr_sum} -> PASS"
            )
        else:
            checks.append(f"{name}: sum(total_employees)={group_emp_sum} -> PASS")

    return checks


def df_to_markdown(df: pd.DataFrame) -> str:
    """Format a DataFrame as a clean GitHub-flavored Markdown table."""
    headers = [str(col) for col in df.columns]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for _, row in df.iterrows():
        cells = [str(row[col]) for col in df.columns]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def write_summary_markdown(
    queries: list[dict[str, str]],
    results: dict[str, pd.DataFrame],
    verification_checks: list[str],
    summary_path: Path,
) -> None:
    """Write combined SQL execution results and verification checks to Markdown."""
    sections = [
        "# SQL Analysis Summary",
        "",
        f"**Database:** `data/employee_attrition.db`  ",
        f"**Queries Executed:** `{len(queries)}`  ",
        "**CSV Exports Directory:** `reports/sql_results/`",
        "",
        "## Verification Checks",
        "",
    ]
    for check in verification_checks:
        sections.append(f"- {check}")

    sections.append("")
    sections.append("## Query Results")
    sections.append("")

    for idx, q in enumerate(queries, start=1):
        name = q["name"]
        title = q["title"]
        df_res = results[name]
        sections.append(f"### {idx}. {title}")
        sections.append(f"**CSV Output:** `reports/sql_results/{name}.csv` ({len(df_res)} rows)")
        sections.append("")
        sections.append(df_to_markdown(df_res))
        sections.append("")

    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text("\n".join(sections), encoding="utf-8")


def main() -> None:
    """Run all SQL queries, export CSVs, verify totals, and write summary report."""
    try:
        if not DB_PATH.exists():
            raise FileNotFoundError(
                f"SQLite database not found at {DB_PATH}. Run scripts/load_database.py first."
            )
        if not CLEANED_CSV_PATH.exists():
            raise FileNotFoundError(f"Cleaned CSV not found at {CLEANED_CSV_PATH}.")

        queries = parse_sql_queries(QUERIES_PATH)
        cleaned_df = pd.read_csv(CLEANED_CSV_PATH)
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)

        results: dict[str, pd.DataFrame] = {}
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("PRAGMA foreign_keys = ON;")
            for q in queries:
                name = q["name"]
                df_res = pd.read_sql_query(q["sql"], conn)
                results[name] = df_res
                out_csv = RESULTS_DIR / f"{name}.csv"
                df_res.to_csv(out_csv, index=False)
                print(f"Exported {name}: {len(df_res)} rows -> {out_csv}")

        checks = verify_totals(results, cleaned_df)
        write_summary_markdown(queries, results, checks, SUMMARY_PATH)

        print("\nVerification Checks:")
        for line in checks:
            print(f"  * {line}")
        print(f"\nCombined summary written to: {SUMMARY_PATH}")

    except (FileNotFoundError, sqlite3.Error, ValueError, AssertionError) as exc:
        print(f"ERROR running SQL analysis: {exc}")
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
