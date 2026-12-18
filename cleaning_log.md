# Retail Profitability – Data Cleaning Log

## Project Overview
This project cleans simulated retail transaction records to prepare a reliable dataset for profitability analysis.

## Input Dataset
- File: retail-sales-raw.csv
- Original records: 525
- Original columns: 8

## Data Quality Issues Identified
- 25 exact duplicate records
- 10 invalid dates after duplicate removal
- 8 records with missing unit prices after duplicate removal
- Inconsistent category formatting, including extra spaces and differences in capitalization

## Cleaning Actions
1. Loaded the raw CSV dataset using Pandas.
2. Inspected records, columns, data types, and missing values.
3. Identified and removed exact duplicate copies, keeping the first occurrence.
4. Converted dates to datetime format and identified invalid dates.
5. Identified records with missing unit prices.
6. Quarantined records with invalid dates or missing unit prices.
7. Trimmed category and region labels and standardized category capitalization.
8. Calculated transaction value as quantity multiplied by unit price for non-returned records.
9. Assigned transaction value 0 to returned records.
10. Exported cleaned data, quarantined records, duplicate records, and a quality summary.

## Final Results
- Original records: 525
- Exact duplicate copies removed: 25
- Records after deduplication: 500
- Quarantined records: 17
- Accepted clean records: 483

## Validation
- Clean dataset contains no exact duplicates.
- Clean dataset contains no missing unit prices.
- Clean dataset contains no invalid dates.
- Transaction values contain no missing values.
- Returned records have transaction value 0.
- Row reconciliation: 483 + 17 + 25 = 525.

## Assumptions
- Exact duplicate rows are duplicate copies and only one copy is retained.
- Repeated order IDs are not automatically removed unless the full records are exact duplicates.
- Records with invalid dates or missing unit prices are quarantined rather than deleted permanently.
- Returned records have transaction value 0 for this analysis.

## Limitations
- The dataset is simulated and does not represent actual retail business transactions.
- Quarantined records require further investigation before they can be used.
- The analysis is based on the supplied dataset and its documented assumptions.