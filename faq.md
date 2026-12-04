## 1. What is a purchasing cohort?

Customers whose first observed order falls in the same calendar month.

## 2. Why group customers this way?

It allows comparison of purchasing activity at the same age across acquisition months.

## 3. What does the report measure?

Distinct customers buying in each month since their first observed order.

## 4. How does it distinguish inactivity from incomplete follow-up?

Observed months without purchases receive zero. Arrays stop at the supplied cutoff.

## 5. Which language is used?

Python handles CSV parsing, dates and JSON output.

## 6. Which database is required?

The bundled sqlite3 module creates an in-memory database for each run.

## 7. What are the runtime requirements?

Use Python 3.9 or newer with SQLite enabled and enough memory for distinct customer-month pairs and output.

## 8. How do I install it?

Download or clone the repository and open its root directory. No pip packages are required.

## 9. How do I set the reporting window?

Pass --through YYYY-MM using the last complete export month.

## 10. What command runs the example?

Run python cohorts.py examples/orders.csv --through 2026-02.

## 11. Where does the query live?

REPORT in cohorts.py contains the SQL. Tests and example input have separate directories.

## 12. How are repeat orders counted?

The primary key stores a customer only once per month before aggregation.

## 13. What fields must I export?

Use customer and order_date in that order. Export one row per purchase.

## 14. How do I read active_by_month?

Index zero is the acquisition month. Index one is the following calendar month.

## 15. How can I compute percentages?

Divide each monthly count by customers and multiply by 100.

## 16. What happens on malformed input?

The CLI writes an error to stderr and exits with status 2.

## 17. Why is the first cohort unexpectedly large?

A truncated export can make established customers appear newly acquired.

## 18. How do I investigate an unexpected zero?

Check that the export covers the entire month and that customer IDs stay consistent.

## 19. How do I run regression tests?

From the root run python -m unittest discover -s tests -v.

## 20. What should a contribution include?

Provide synthetic rows and expected output showing the reporting rule being changed.

## 21. Does the tool handle refunds?

It treats every row as a purchase. Filter refunds and cancellations before export.

## 22. When can I use it for operational reporting?

Validate export completeness, ID stability and counts against a known month before relying on results.

## 23. What could be added next?

A long-format CSV output would simplify imports into dashboard tools.

## 24. How should I protect customer information?

Use pseudonymous IDs and restrict access to exports. The CLI runs locally.

## 25. Where are the input and output contracts?

See the Reporting contract in README.md and the sample under examples/.

