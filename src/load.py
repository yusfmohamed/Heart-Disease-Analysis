import logging
import urllib.parse
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

SERVER = r"localhost\SQLEXPRESS"   # change to your server name from SSMS
DATABASE = "HeartDiseaseDB"
TABLE = "heart_patients"


def get_engine():
    params = urllib.parse.quote_plus(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    return create_engine(
        f"mssql+pyodbc:///?odbc_connect={params}", fast_executemany=True
    )


def load(df: pd.DataFrame, engine) -> None:
    # Convert NaN/NA to None so SQL Server stores NULL
    df = df.astype(object).where(df.notna(), None)

    # Truncate then append = safe to re-run without duplicating rows
    with engine.begin() as conn:
        conn.execute(text(f"TRUNCATE TABLE dbo.{TABLE}"))
        df.to_sql(TABLE, conn, schema="dbo", if_exists="append", index=False)

    logging.info("Loaded %d rows into %s.dbo.%s", len(df), DATABASE, TABLE)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    project_root = Path(__file__).resolve().parent.parent
    clean_path = project_root / "data" / "clean" / "heart_clean.csv"

    df = pd.read_csv(clean_path)
    engine = get_engine()
    load(df, engine)

    # Verify the load
    with engine.connect() as conn:
        count = conn.execute(text(f"SELECT COUNT(*) FROM dbo.{TABLE}")).scalar()
    logging.info("Row count in database: %d", count)