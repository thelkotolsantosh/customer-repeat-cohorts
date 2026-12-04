# Customer Repeat Cohorts

Group customers by their first observed purchase month and count how many bought again in each later month. Analysts can distinguish a month with zero purchases from a future month outside the export.

## Quick start

Download the source and run from the repository root with Python 3.9+ and its sqlite3 module. No package installation or configuration files are required.

    python cohorts.py examples/orders.csv --through 2026-02
    python -m unittest discover -s tests -v

The December cohort contains two customers. Its active counts are [2, 0, 1] for December, January and February. January's single customer has counts [1, 0].

## Reporting contract

Supply UTF-8 CSV with the exact header customer,order_date and dates in YYYY-MM-DD format. Use stable customer IDs. The cutoff includes its entire calendar month. Choose the last month with complete data. The SQLite query groups distinct customer-month pairs. Each JSON row contains the acquisition month, cohort size and an array beginning at month zero. Divide a count by the cohort size for the share active. Missing earlier orders can shift a customer's cohort. Empty months within the observed window count as zero.

The database lives in memory and closes after each report. Redirect stdout to save results. Source and query are in cohorts.py, with synthetic data under examples and regression cases under tests. See [FAQ](faq.md) for interpretation.
