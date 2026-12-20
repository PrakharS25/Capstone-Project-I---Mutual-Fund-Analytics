# Day 1 — Data Quality & AMFI Validation Summary

- **Fund Master Coverage:** `fund_master` contains **40 unique AMFI scheme codes**.
- **NAV History Coverage:** `nav_history` contains **40 unique AMFI scheme codes**.
- **Referential Integrity:** **0 codes** from `fund_master` are missing in `nav_history`, and **0 extra codes** appear in `nav_history` outside `fund_master`.
- **Anomalies Noted:** (Replace this line with any missing values/duplicates you saw in `day1_output.txt`, or write `None found` if all were clean.)
- **Result:** 100% AMFI code alignment achieved; ready for Day 2 data cleaning.