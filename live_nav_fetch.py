import os
import time
import requests
import pandas as pd

OUTPUT_DIR = "data/raw/live_nav"
os.makedirs(OUTPUT_DIR, exist_ok=True)

SCHEMES = {
    125497: "HDFC_Top_100_Direct",
    119551: "SBI_Bluechip",
    120503: "ICICI_Bluechip",
    118632: "Nippon_Large_Cap",
    119092: "Axis_Bluechip",
    120841: "Kotak_Bluechip",
}

for code, name in SCHEMES.items():
    print(f"Fetching {name} ({code})...")
    data = requests.get(f"https://api.mfapi.in/mf/{code}", timeout=20).json()

    df = pd.DataFrame(data["data"])
    meta = data["meta"]

    df["scheme_code"] = meta.get("scheme_code", code)
    df["scheme_name"] = meta.get("scheme_name", name)
    df["fund_house"] = meta.get("fund_house", "")
    df["scheme_category"] = meta.get("scheme_category", "")
    df["scheme_type"] = meta.get("scheme_type", "")

    path = f"{OUTPUT_DIR}/{code}_{name}.csv"
    df.to_csv(path, index=False)
    print(f"  Saved {len(df)} rows -> {path}")

    time.sleep(0.5)