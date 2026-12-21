# Who complains about whom? Consumer finance complaints, Jan–Feb 2026

An analysis of about 1 million complaints filed with the CFPB, looking at where complaints concentrate and how differently companies resolve them.

## Question
If you ran a product at a mid-size bank or fintech, where do customer complaints concentrate, and how does complaint handling compare across companies?

## Key findings

**1. Credit reporting dominates, so I set it aside.**
89% of all complaints are about credit reporting, mostly against the three credit bureaus. That's a different market with its own dynamics, so the rest of the analysis focuses on the other 114,613 complaints, where banks and fintechs compete.

![Product mix](figures/01_product_mix.png)

**2. Response time isn't a differentiator, except for student loans.**
Almost every company with 500+ complaints responds on time 97–100% of the time. The two exceptions are student loan servicers: MOHELA (25%) and a servicer under contract with Federal Student Aid (0%).

![Timeliness](figures/02_timeliness.png)

**3. Banks resolve complaints very differently, even for the same product.**
Bank of America reports monetary relief on 38.5% of checking complaints and 35.3% of credit card complaints. Chase reports 7.4% and 10.0%. At first I suspected product mix, but the two banks have almost the same mix, and the gap holds within each product. What explains it isn't something this data can answer. It could be the kinds of issues customers raise, or how each bank labels its outcomes.

![Bank monetary relief](figures/03_bank_monetary_relief.png)

## Data
- [CFPB Consumer Complaint Database narratives archive](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/), export covering complaints received Jan 1 – Feb 28, 2026: 1,038,383 complaints, 16 columns.
- CFPB published this as an archive of complaints "previously published" in the database. This export doesn't include some columns from older versions (e.g., consumer consent).
- Raw data isn't in this repo (366 MB). See "How to run" below.

## Approach
- Queried the raw CSV with DuckDB (SQL without loading it all into memory), then converted it to Parquet for faster queries.
- Checked data quality first: date range, unique IDs, product mix, narrative coverage.
- Compared rates, not counts, because big banks have more customers. Required 500+ complaints for timeliness rates so small companies don't add noise.
- Tested the bank gap within the same product before treating it as a finding.

## Limitations
- Product categories are chosen by the person filing, so they're noisy (e.g., credit bureaus appear under debt collection).
- Company response is reported by the company itself, so labeling practices may differ between companies.
- Complaint counts aren't adjusted for company size (the data has no customer counts).
- Only 3.3% of complaints include narrative text, and sharing it is opt-in, so narratives aren't a random sample.
- Two months of data: no trends over time.

## How to run
1. Install [uv](https://docs.astral.sh/uv/), then run `uv sync`.
2. Download the Jan–Feb 2026 export from the CFPB archive and unzip it into `data/raw/`.
3. Run the notebooks in order: `01_first_look` → `02_company_analysis` → `03_charts`.

## Repo structure
- `notebooks/`: the analysis, in order
- `src/consumer_complaints_analysis/charts.py`: shared chart styling
- `figures/`: charts used in this README
- `LOG.md`: working log

## What's next
Only 3.3% of complaints have narratives, but that's still about 34,000 written complaints. Since the product categories are unreliable, my next project uses an LLM to re-classify complaints from their text and measures how accurate that is.