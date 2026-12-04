"""Report monthly purchasing activity for first-observed customer cohorts."""
import argparse
import csv
import json
import sqlite3
from datetime import date

REPORT = """
WITH members AS (
    SELECT customer, MIN(month) AS cohort FROM activity GROUP BY customer
), sizes AS (
    SELECT cohort, COUNT(*) AS customers FROM members GROUP BY cohort
), totals AS (
    SELECT cohort, month - cohort AS age, COUNT(*) AS active
    FROM members JOIN activity USING (customer) GROUP BY cohort, age
)
SELECT cohort, age, customers, active
FROM sizes JOIN totals USING (cohort) ORDER BY cohort, age
"""


def month_number(day):
    return day.year * 12 + day.month - 1


def report(stream, through):
    cutoff = month_number(through)
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != ["customer", "order_date"]:
        raise ValueError("expected customer,order_date header")
    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE activity(customer TEXT, month INTEGER, PRIMARY KEY(customer, month))")
        for customer, raw in rows:
            if not customer.strip():
                raise ValueError("empty customer ID")
            day = date.fromisoformat(raw)
            if raw != day.isoformat():
                raise ValueError("use YYYY-MM-DD dates")
            month = month_number(day)
            if month <= cutoff:
                db.execute("INSERT OR IGNORE INTO activity VALUES (?, ?)", (customer, month))
        result = {}
        for cohort, age, size, active in db.execute(REPORT):
            if cohort not in result:
                result[cohort] = dict(cohort=f"{cohort // 12:04}-{cohort % 12 + 1:02}",
                                      customers=size, active_by_month=[0] * (cutoff - cohort + 1))
            result[cohort]["active_by_month"][age] = active
        return list(result.values())
    finally:
        db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders")
    parser.add_argument("--through", required=True, help="last complete month, YYYY-MM")
    args = parser.parse_args()
    try:
        cutoff = date.fromisoformat(args.through + "-01")
        if cutoff.isoformat()[:7] != args.through:
            raise ValueError("use YYYY-MM")
        with open(args.orders, encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(report(stream, cutoff), indent=2))
    except (ValueError, OSError, csv.Error, sqlite3.Error) as error:
        parser.exit(2, f"Report failed: {error}\n")
