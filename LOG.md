## 2026-12-16
- Set up project with uv (Python 3.12, pandas, duckdb, ipykernel).
- Next: download CFPB archive Jan–Feb 2026 and take a first look.

## 2026-12-18
- Downloaded CFPB archive Jan-Feb 2026 (one CSV, ~366 MB) and queried it with DuckDB.
- 1,038,383 complaints, 16 columns. Data checks out: dates cover Jan 1 - Feb 28, Complaint IDs are unique.
- Found: credit reporting is 89% of all complaints; only 3.3% have narrative text (opt-in, so not a random sample).
- Decision: focus Project 1 on non-credit-reporting complaints (~114K), where banks and fintechs compete.
- Next: convert CSV to Parquet, then company-level analysis (volume, timely response, resolution type).

## 2026-12-18
- Company-level analysis on non-credit-reporting complaints (02_company_analysis.ipynb).
- Found: student loan servicers are the only timeliness outliers; resolution mix differs a lot between banks. Details in notebook.
- Next: compare banks within the same product before trusting the resolution gap.

## 2026-12-21
- Within the same product, Bank of America reports monetary relief 3–5× as often as Chase. Product mix doesn't explain the gap; differences in issue type or in how banks label outcomes might.

## 2026-12-21
- Charts. The charts provide a clearer visual representation of what we found through the company analysis.