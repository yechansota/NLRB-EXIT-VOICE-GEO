# Source data

This folder contains two small FRED series used directly in the analysis:

- `JTSQUR.csv` — National Quits Rate (BLS JOLTS, via FRED)
- `UNRATE.csv` — National Unemployment Rate (via FRED)

## Missing file: `combined_panel.csv.gz`

The main NLRB case file (`combined_panel.csv.gz`, ~42 MB, 266,608 cases) is **not included in this repository** to keep it lightweight. To reproduce the analysis, obtain it from one of:

1. The main project repository: [nlrb-exit-voice-analysis](https://github.com/yechansota/nlrb-exit-voice-analysis) (`data/raw/combined_panel.csv.gz`)
2. Rebuild it from the public NLRB Cases & Decisions database: [nlrb.gov/search/case](https://www.nlrb.gov/search/case)

Place the file at `data/raw/combined_panel.csv.gz`, then run:

```bash
pip install -r requirements.txt
python scripts/01_geo_analysis.py
python scripts/02_visualizations.py
```

## Expected schema (combined_panel.csv.gz)

Key columns used: `Case Number`, `case_subtype` (CA/CB/RC), `Date Filed`, `Date Closed`, `state`, `Employees on charge/petition`, `Allegations`, `Reason Closed`, `Status`.
