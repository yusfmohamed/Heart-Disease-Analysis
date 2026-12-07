import logging
from pathlib import Path

import pandas as pd


logger = logging.getLogger(__name__)


def extract_data() -> pd.DataFrame:
    # Build the CSV path from this file so extraction works from any directory.
    csv_path = Path(__file__).resolve().parent.parent / "data" / "raw" / "dataset.csv"

    # Log the source file and load it into a DataFrame.
    logger.info("Reading heart disease data from %s", csv_path)
    df = pd.read_csv(csv_path)

    # Print the requested overview of the loaded data.
    print("Shape:")
    print(df.shape)
    print("\nData types:")
    print(df.dtypes)
    print("\nMissing values per column:")
    print(df.isnull().sum())
    print("\nFirst 5 rows:")
    print(df.head())

    # Log successful extraction and return the loaded data.
    logger.info("Loaded heart disease data with shape %s", df.shape)
    return df


if __name__ == "__main__":
    # Configure informational logging when this module is run directly.
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    extract_data()
