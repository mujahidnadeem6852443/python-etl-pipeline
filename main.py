from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_to_sqlite, validate_load
from etl.utils import log

def main():
    log("Starting ETL pipeline")

    raw_file = "data/raw_sales.csv"
    log("Extracting data")
    df_raw = extract_data(raw_file)

    log("Transforming data")
    df_transformed = transform_data(df_raw)

    log("Loading into SQLite DB")
    load_to_sqlite(df_transformed)

    log("Validating load")
    result = validate_load()

    log("ETL pipeline completed successfully\n")
    print("Customer purchase totals:")
    for row in result:
        print(row)

if __name__ == "__main__":
    main()
