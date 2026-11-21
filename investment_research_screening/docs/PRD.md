# Product Requirements Document — Investment Research Screener

## Problem
Investment and research teams may need a consistent first-pass method to compare companies across a defined set of operating and market indicators.

## Target users
Investment analysts, corporate strategy teams, business analysts and finance students.

## Goal
Enable users to screen a company universe with configurable thresholds, transparent scoring and visible risk flags.

## MVP scope
1. Load sample companies or upload a CSV
2. Edit company metrics
3. Configure screening thresholds
4. Calculate weighted score and screening outcome
5. Display risk flags and score comparison
6. Export results to CSV

## Scoring
Revenue growth 30 points; EBITDA margin 25; leverage 25; market growth 20. The weights are illustrative and configurable in a future iteration.

## Proposed KPIs
- Time to complete an initial screen
- Percentage of records with complete required metrics
- Analyst override rate
- CSV export rate
- User-reported usefulness of risk flags

## Risks
Data comparability, stale or unaudited inputs, arbitrary thresholds and false confidence from numeric scores.

## Mitigations
Show transparent criteria, allow edits, expose risk flags, label sample data as fictional and require human review.
