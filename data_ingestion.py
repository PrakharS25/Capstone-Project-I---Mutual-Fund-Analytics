import os
import glob
import pandas as pd

RAW_DIR = "data/raw"
datasets = {}

# 1. Load and inspect all CSVs
for path in sorted(glob.glob(f"{RAW_DIR}/*.csv")):
    name = os.path.basename(path)
    df = pd.read_csv(path)
    datasets[name] = df

    print(f"\n=== {name} ===")
    print("Shape:", df.shape)
    print("\nDtypes:\n", df.dtypes)
    print("\nHead:\n", df.head())
    print("\nDuplicates:", df.duplicated().sum())
    print("Missing values:\n", df.isnull().sum()[df.isnull().sum() > 0])

# Helper to grab the first matching filename
fm_file = next((k for k in datasets if "fund_master" in k.lower()), None)
nav_file = next((k for k in datasets if "nav_history" in k.lower()), None)

# 2. Explore fund_master
if fm_file:
    fm = datasets[fm_file]
    print(f"\n=== EXPLORING {fm_file} ===")
    for col in fm.columns:
        if any(word in col.lower() for word in ["house", "amc", "category", "risk"]):
            print(f"\n{col} ({fm[col].nunique()} unique):")
            print(sorted(fm[col].dropna().astype(str).unique()))

# 3. Validate AMFI codes between fund_master and nav_history
if fm_file and nav_file:
    fm = datasets[fm_file]
    nav = datasets[nav_file]

    fm_col = next(c for c in fm.columns if "code" in c.lower())
    nav_col = next(c for c in nav.columns if "code" in c.lower())

    fm_codes = set(fm[fm_col].dropna().astype(str).str.strip())
    nav_codes = set(nav[nav_col].dropna().astype(str).str.strip())

    print("\n=== AMFI VALIDATION ===")
    print("fund_master unique codes:", len(fm_codes))
    print("nav_history unique codes:", len(nav_codes))
    print("Missing in nav_history:", len(fm_codes - nav_codes))
    print("Extra in nav_history:  ", len(nav_codes - fm_codes))