# Local File ETL Pipeline (Python)

This is a fully self-contained ETL pipeline built using pure Python.
It demonstrates a realistic Extract → Transform → Load workflow.

## Data Flow

- Extract: Reads CSV from local /data folder
- Transform: Cleans values, formats types, calculates tax amounts
- Load: Writes results into a local SQLite database (sales.db)
- Validate: Runs SQL queries to confirm output

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run the pipeline:
   python main.py

3. Output:
   - Cleaned data table in SQLite: sales.db
   - Printed validation summary
