# Retail Profitability – Data Cleaning Project

## Project Description
This project cleans simulated retail transaction records using Python and Pandas. The goal is to identify data quality issues and produce a reliable dataset for retail profitability analysis.

## Tools Used
- Python 3
- Pandas
- NumPy
- Visual Studio Code

## Input Files
- `retail-sales-raw.csv` – Original transaction dataset
- `data-dictionary.xlsx` – Dataset column definitions
- `validation-template.csv` – Supplied validation template

## Python Script
- `clean_retail_data.py` – Performs data inspection, cleaning, validation, and export.

## Cleaning Workflow
1. Load the original CSV file.
2. Inspect dataset structure and missing values.
3. Detect and remove exact duplicate copies.
4. Identify invalid dates.
5. Identify missing unit prices.
6. Quarantine records with invalid dates or missing prices.
7. Standardize text fields such as category and region.
8. Calculate transaction values for non-returned records.
9. Validate the cleaned dataset.
10. Export clean data and quality reports.

## Output Files
- `cleaned_retail_sales.csv` – Clean dataset with transaction value
- `quarantined_records.csv` – Records requiring further review
- `removed_exact_duplicates.csv` – Duplicate copies removed
- `data_quality_summary.csv` – Summary of cleaning results
- `cleaning_log.md` – Cleaning decisions and assumptions
- `validation_results.csv` – Validation evidence

## Results
- Original records: 525
- Exact duplicate copies removed: 25
- Quarantined records: 17
- Clean records: 483

## Assumptions
- Only exact duplicate copies are removed.
- Repeated order IDs are not automatically considered duplicates.
- Invalid dates and missing unit prices cause records to be quarantined.
- Returned records have transaction value 0.

## Limitations
- The dataset is simulated.
- Quarantined records require further investigation.
- Results depend on the supplied dataset and cleaning assumptions.

## How to Run
Open a terminal in the project folder and run:

```bash
python clean_retail_data.py
```

The script generates the cleaned dataset and quality reports.

## Author
Data Analyst Project – Retail Profitability
