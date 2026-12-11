"""Download the prepared Chicago course datasets and build a local SQLite DB."""

from pathlib import Path
import sqlite3

import pandas as pd

BASE_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-DB0201EN-SkillsNetwork/labs/"
    "FinalModule_Coursera_V5/data/"
)

DATASETS = {
    "CENSUS_DATA": "ChicagoCensusData.csv",
    "CHICAGO_PUBLIC_SCHOOLS": "ChicagoPublicSchools.csv",
    "CHICAGO_CRIME_DATA": "ChicagoCrimeData.csv",
}

DB_PATH = Path(__file__).with_name("FinalDB.db")


def main() -> None:
    """Download each CSV and replace its corresponding SQLite table."""
    with sqlite3.connect(DB_PATH) as connection:
        for table_name, filename in DATASETS.items():
            url = BASE_URL + filename
            print(f"Loading {filename} into {table_name}...")
            frame = pd.read_csv(url)

            if frame.empty:
                raise ValueError(f"The downloaded dataset is empty: {filename}")

            frame.to_sql(
                table_name,
                connection,
                if_exists="replace",
                index=False,
                chunksize=1000,
            )
            print(f"  Loaded {len(frame):,} rows and {len(frame.columns)} columns.")

        table_names = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name",
            connection,
        )
        print("\nDatabase created:", DB_PATH)
        print("Tables:")
        print(table_names.to_string(index=False))


if __name__ == "__main__":
    main()
