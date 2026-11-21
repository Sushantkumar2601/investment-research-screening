# Investment Research & Company Screening

A Streamlit prototype for comparing companies using transparent financial and market criteria. Users can edit a sample universe or upload their own CSV, tune screening thresholds, inspect scores and risk flags, and export results.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## CSV format
Required columns:
`Company, Sector, Revenue Growth %, EBITDA Margin %, Debt / EBITDA, Market Growth %`

## Scoring model
- Revenue growth meets threshold: 30 points
- EBITDA margin meets threshold: 25 points
- Debt / EBITDA is within threshold: 25 points
- Market growth meets threshold: 20 points

All sample data is fictional. This prototype is educational and does not provide investment advice.
