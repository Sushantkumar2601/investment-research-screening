# User Stories & Acceptance Criteria

## Epic: Company data management
- As an analyst, I want to upload a CSV so that I can screen my own company universe.
  - Given a CSV is uploaded, when required columns are present, then the app loads the records.
  - If required columns are missing, then the app explains the expected schema.
- As an analyst, I want to edit metrics so that I can correct source data before screening.
  - When I edit a metric, then the score and outcome recalculate.

## Epic: Screening configuration
- As an analyst, I want to set thresholds so that the screen reflects my investment criteria.
  - When I change a threshold, then all company scores and risk flags update.

## Epic: Results and export
- As an analyst, I want to see ranked results and risk flags so that I can identify companies for further review.
  - Each company displays a score, outcome and threshold-based flags.
- As an analyst, I want to export the results so that I can continue analysis offline.
  - Clicking export downloads the results as CSV.
