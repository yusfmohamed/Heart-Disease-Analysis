import pandas as pd
import numpy as np
import logging
from pathlib import Path

# Set to True only after you've confirmed target=1 means "no disease" in this file
TARGET_IS_INVERTED = True

def transform(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # 1. Remove exact duplicates
    before = len(df)
    df = df.drop_duplicates()
    logging.info("Dropped %d duplicate rows", before - len(df))

    # 2. Readable column names
    df = df.rename(columns={
        "cp": "chest_pain_type",
        "trestbps": "resting_bp",
        "chol": "cholesterol",
        "fbs": "fasting_blood_sugar_high",
        "restecg": "resting_ecg",
        "thalach": "max_heart_rate",
        "exang": "exercise_angina",
        "oldpeak": "st_depression",
        "slope": "st_slope",
        "ca": "major_vessels",
        "thal": "thalassemia",
    })

    # 3. Invalid codes -> missing
    df.loc[df["major_vessels"] == 4, "major_vessels"] = np.nan
    df.loc[df["thalassemia"] == 0, "thalassemia"] = np.nan

    # 4. Decode the columns that are safe to decode
    df["sex"] = df["sex"].map({1: "male", 0: "female"})
    df["exercise_angina"] = df["exercise_angina"].map({1: True, 0: False})
    df["fasting_blood_sugar_high"] = df["fasting_blood_sugar_high"].map({1: True, 0: False})

    # 5. Target with a clear name
    df["has_heart_disease"] = (df["target"] == 0) if TARGET_IS_INVERTED else (df["target"] == 1)
    df = df.drop(columns=["target"])

    # 6. Age groups
    df["age_group"] = pd.cut(df["age"], bins=[0, 39, 49, 59, 69, 120],
                             labels=["<40", "40-49", "50-59", "60-69", "70+"])

    # 7. Basic quality checks
    assert df["age"].between(1, 120).all()
    assert df["resting_bp"].between(50, 250).all()

    return df
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    project_root = Path(__file__).resolve().parent.parent
    raw_path = project_root / "data" / "raw" / "dataset.csv"
    clean_path = project_root / "data" / "clean" / "heart_clean.csv"

    logging.info("Reading %s", raw_path)
    raw_df = pd.read_csv(raw_path)

    clean_df = transform(raw_df)

    print("\nShape:", clean_df.shape)
    clean_df.info()
    print("\nMissing values per column:")
    print(clean_df.isna().sum())
    print("\nDisease rate (%):", round(clean_df["has_heart_disease"].mean() * 100, 1))
    print(clean_df.head())

    clean_path.parent.mkdir(parents=True, exist_ok=True)
    clean_df.to_csv(clean_path, index=False)
    logging.info("Saved clean data to %s", clean_path)