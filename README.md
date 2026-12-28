# Account Reconciliation | Swynex Accounting & Finance Internship

**Task 02 — Reconcile Accounts**

A project-based accounting exercise using fictional journal-entry data to check debit/credit balances and reconcile journal references.

> This repository contains synthetic practice data only. It is not a real client engagement and does not connect to live accounting systems.

## Project objectives

- Review the supplied journal-entry dataset.
- Check that total debits equal total credits.
- Reconcile each journal reference.
- Summarize activity by account.
- Run and document at least three validation cases.
- Preserve the original input and provide reproducible outputs.

## Key results

| Measure | Result |
|---|---:|
| Journal records reviewed | 160 |
| Unique references | 80 |
| Total debits | 26,000 |
| Total credits | 26,000 |
| Overall difference | 0 |
| References reconciled | 80 / 80 |
| Unreconciled references | 0 |
| Validation cases | 3 / 3 passed |

Amounts are shown in the units supplied. The source files do not specify a currency.

## Repository contents

| File | Description |
|---|---|
| `01_original_practice_data.csv` | Copy of the supplied practice input |
| `data_dictionary.csv` | Definitions of the six input fields |
| `02_reconciliation_by_reference.csv` | Debit and credit totals by journal reference |
| `03_account_summary.csv` | Debit and credit totals by account |
| `04_reconciliation_summary.csv` | Overall control totals |
| `05_validation_results.csv` | Three validation cases with expected and observed results |
| `validation-template_completed.csv` | Completed supplied validation template |
| `validation-template_original.csv` | Original blank validation template |
| `Reconciliation_Workbook.xlsx` | Excel workbook with source data, summaries and tests |
| `Reconciliation_Report.pdf` | Summary report for review |
| `reconcile.py` | Python script to reproduce reference reconciliation |
| `README.md` | Project documentation |

## Input fields

The source dataset contains these six fields:

- `entry_id` — synthetic entry identifier
- `date` — date in ISO format
- `account` — fictional account name
- `debit` — debit amount in supplied units
- `credit` — credit amount in supplied units
- `reference` — journal reference used for reconciliation

## Method

1. Load the CSV input.
2. Check required columns and missing values.
3. Check for negative debit/credit amounts.
4. Check that a row does not contain both a positive debit and a positive credit.
5. Group entries by `reference`.
6. Compare each reference's debit total with its credit total.
7. Export the reconciliation results.

## Run locally

Requires Python 3.

```bash
pip install -r requirements.txt
python reconcile.py 01_original_practice_data.csv
```

The script creates `reconciliation_output.csv` in the current folder.

## Validation

The three documented cases are:

1. **Normal input:** the supplied dataset is accepted when validation checks pass.
2. **Empty input:** an empty dataset is rejected.
3. **Constraint violation:** a negative debit amount in a separate test copy is rejected.

The altered test data is not written over the original input. See `05_validation_results.csv` for expected results, observed results and evidence.

## Assumptions and limitations

- Amounts are interpreted in the units supplied; no currency is stated in the source.
- A journal reference is considered reconciled when its total debits equal its total credits.
- This is a reference-level journal balance check. It does not independently verify bank statements, invoices, receipts, account coding or the economic validity of transactions.
- All data is fictional and intended for learning and demonstration.

## Tools

- Python 3
- pandas
- Microsoft Excel-compatible workbook format

## Project note

Completed as a simulated project-based assignment for the Swynex Accounting & Finance Internship curriculum.
