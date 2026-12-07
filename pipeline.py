import logging
from pathlib import Path

import pandas as pd
from transform import transform
from load import load, get_engine

def run():
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    root = Path(__file__).resolve().parent

    raw = pd.read_csv(root / "data" / "raw" / "dataset.csv")   # or call your extract function
    logging.info("Extracted %d rows", len(raw))

    clean = transform(raw)
    logging.info("Transformed to %d rows", len(clean))

    load(clean, get_engine())
    logging.info("Pipeline finished")

if __name__ == "__main__":
    run()