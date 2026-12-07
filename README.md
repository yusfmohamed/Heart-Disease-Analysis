# ❤️ Heart Disease Analysis — ETL Pipeline & Exploratory Analysis

An end-to-end data project that takes a raw clinical heart-disease dataset, cleans and transforms it with a modular Python **ETL pipeline**, loads it into analysis-ready storage, and explores the risk factors behind heart disease using **SQL** and **Jupyter**.

---

## 📌 Project Overview

Heart disease is one of the leading causes of death worldwide. This project looks at patient records (age, sex, chest pain type, blood pressure, cholesterol, max heart rate, ECG results, and more) to answer questions such as:

- Which clinical features are most strongly associated with heart disease?
- How do age and sex relate to disease prevalence?
- Do chest pain type, exercise-induced angina, or ST depression separate patients with and without the disease?
- What does a typical high-risk patient look like?

The project has two parts:

| Part | What it does |
|------|--------------|
| **Data Engineering** | A reproducible ETL pipeline (`extract → transform → load`) that turns the raw CSV into a clean, documented dataset |
| **Data Analysis** | SQL queries and a Jupyter notebook that explore the clean data and present the findings |

---

## 🗂️ Project Structure

```
heart-disease/
├── data/
│   ├── raw/
│   │   └── dataset.csv          # Original, untouched source data
│   └── clean/
│       └── heart_clean.csv      # Output of the ETL pipeline
├── notebooks/
│   └── analysis.ipynb           # EDA, visualizations, and insights
├── sql/
│   └── analysis.sql             # Analytical SQL queries
├── src/
│   ├── extract.py               # Reads the raw data
│   ├── transform.py             # Cleans, renames, validates, and decodes
│   └── load.py                  # Writes the clean data to its destination
├── pipeline.py                  # Runs the full ETL pipeline end to end
└── README.md
```

---

## ⚙️ ETL Pipeline

```
 data/raw/dataset.csv
        │
        ▼
  ┌───────────┐     ┌─────────────┐     ┌──────────┐
  │  Extract  │ ──▶ │  Transform  │ ──▶ │   Load   │
  └───────────┘     └─────────────┘     └──────────┘
                                              │
                                              ▼
                                data/clean/heart_clean.csv
```

### 1. Extract — `src/extract.py`
Reads the raw CSV into a pandas DataFrame.

### 2. Transform — `src/transform.py`
- **Removes exact duplicate rows** and logs how many were dropped.
- **Renames cryptic column codes to readable names:**

  | Original | Renamed |
  |----------|---------|
  | `cp` | `chest_pain_type` |
  | `trestbps` | `resting_bp` |
  | `chol` | `cholesterol` |
  | `fbs` | `fasting_blood_sugar_high` |
  | `restecg` | `resting_ecg` |
  | `thalach` | `max_heart_rate` |
  | `exang` | `exercise_angina` |
  | `oldpeak` | `st_depression` |
  | `slope` | `st_slope` |
  | `ca` | `major_vessels` |
  | `thal` | `thalassemia` |

- **Converts invalid codes to missing values:** `major_vessels = 4` and `thalassemia = 0` are not valid categories in the original data dictionary, so they are set to `NaN` rather than treated as real values.
- **Decodes categorical columns** into readable labels (for example `sex`: `1 → male`, `0 → female`).
- **Handles target encoding** through the `TARGET_IS_INVERTED` flag (see *Data Notes* below).

### 3. Load — `src/load.py`
Writes the cleaned dataset to `data/clean/heart_clean.csv`.

### Run the whole pipeline
```bash
python pipeline.py
```

---

## 📊 Analysis

- **`sql/analysis.sql`** — aggregate queries: disease rate by age group, sex, chest pain type, exercise angina, and other features.
- **`notebooks/analysis.ipynb`** — exploratory data analysis with distributions, correlations, and comparisons between patients with and without heart disease.

### Key Findings
> _Replace these with your actual results from the notebook._

- Finding 1 — e.g. which chest pain type is most associated with disease
- Finding 2 — e.g. relationship between max heart rate and disease
- Finding 3 — e.g. differences between male and female patients
- Finding 4 — e.g. effect of exercise-induced angina / ST depression

---

## 🧾 Dataset

| Feature | Description |
|---------|-------------|
| `age` | Age in years |
| `sex` | Biological sex (male / female) |
| `chest_pain_type` | Type of chest pain (0–3) |
| `resting_bp` | Resting blood pressure (mm Hg) |
| `cholesterol` | Serum cholesterol (mg/dl) |
| `fasting_blood_sugar_high` | Fasting blood sugar > 120 mg/dl |
| `resting_ecg` | Resting electrocardiogram results |
| `max_heart_rate` | Maximum heart rate achieved |
| `exercise_angina` | Exercise-induced angina |
| `st_depression` | ST depression induced by exercise relative to rest |
| `st_slope` | Slope of the peak exercise ST segment |
| `major_vessels` | Number of major vessels colored by fluoroscopy (0–3) |
| `thalassemia` | Thalassemia test result |
| `target` | Heart disease diagnosis |

**Source:** _Add the dataset link here (e.g. the UCI Heart Disease dataset / its Kaggle version)._

### ⚠️ Data Notes
- **Target encoding:** In some popular versions of this dataset, `target = 1` actually means **no disease**, the reverse of what you would expect. The `TARGET_IS_INVERTED` flag in `transform.py` handles this. Check it against your source before trusting any results.
- **Duplicates:** Some versions of this dataset contain many repeated rows. They are removed so they don't inflate the counts.
- **Invalid codes:** Values outside the documented categories are treated as missing, not silently kept.

---

## 🛠️ Tech Stack

- **Python 3.13**: pandas, NumPy, logging, pathlib
- **SQL**: analytical queries
- **Jupyter Notebook**: EDA and visualization
- **Matplotlib / Seaborn**: charts _(edit to match what you used)_

---

## 🚀 Getting Started

```bash
# 1. Clone the repo
git clone https://github.com/<your-username>/heart-disease.git
cd heart-disease

# 2. (Optional) create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# 3. Install dependencies
pip install pandas numpy matplotlib seaborn jupyter

# 4. Run the ETL pipeline
python pipeline.py

# 5. Open the analysis notebook
jupyter notebook notebooks/analysis.ipynb
```
