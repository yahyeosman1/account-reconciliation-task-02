#!/usr/bin/env python3
"""Reconcile synthetic journal entries by reference.
Usage: python reconcile.py practice-data.csv
Requires pandas: pip install pandas
"""
import sys
import pandas as pd

REQUIRED = ["entry_id", "date", "account", "debit", "credit", "reference"]

def reconcile(path):
    data = pd.read_csv(path)
    missing_columns = [c for c in REQUIRED if c not in data.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    if data.empty:
        raise ValueError("Input is empty")
    if data[REQUIRED].isna().any().any():
        raise ValueError("Missing values found in required fields")
    for col in ["debit", "credit"]:
        data[col] = pd.to_numeric(data[col], errors="raise")
        if (data[col] < 0).any():
            raise ValueError(f"Negative values found in {col}")
    if ((data["debit"] > 0) & (data["credit"] > 0)).any():
        raise ValueError("A row cannot contain both a positive debit and positive credit")
    result = (data.groupby("reference")
              .agg(entry_count=("entry_id", "count"),
                   debit_total=("debit", "sum"),
                   credit_total=("credit", "sum"))
              .reset_index())
    result["difference_debit_less_credit"] = result["debit_total"] - result["credit_total"]
    result["reconciliation_status"] = result["difference_debit_less_credit"].apply(
        lambda x: "RECONCILED" if x == 0 else "UNRECONCILED")
    result.to_csv("reconciliation_output.csv", index=False)
    print(f"Rows: {len(data)}")
    print(f"Debits: {data['debit'].sum():,.2f}")
    print(f"Credits: {data['credit'].sum():,.2f}")
    print(f"Output: reconciliation_output.csv")
    return result

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python reconcile.py practice-data.csv")
    reconcile(sys.argv[1])
