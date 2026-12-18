
import pandas as pd

# Load the retail sales dataset
df = pd.read_csv("retail-sales-raw.csv")

# Display first 5 records
print("First 5 Records:")
print(df.head())

# Display total rows and columns
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)

# Display dataset information
print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())



# Check exact duplicate records
print("\nExact Duplicate Records:")
print(df.duplicated().sum())

# Display duplicate records
duplicates = df[df.duplicated(keep=False)]

print("\nDuplicate Rows:")
print(duplicates)

# Check repeated order IDs
print("\nRepeated Order IDs:")
print(df["order_id"].duplicated().sum())

# Count order IDs that appear more than once
print("\nOrder IDs appearing multiple times:")
print(df["order_id"].value_counts().loc[lambda x: x > 1])



# Create a working copy
clean_df = df.copy()

# Remove exact duplicate records
clean_df = clean_df.drop_duplicates()

print("\nRecords after removing exact duplicates:")
print(len(clean_df))

# Check invalid dates
clean_df["date"] = pd.to_datetime(
    clean_df["date"],
    errors="coerce"
)

invalid_dates = clean_df["date"].isna().sum()

print("\nInvalid Dates:")
print(invalid_dates)

# Check missing unit prices
missing_prices = clean_df["unit_price"].isna().sum()

print("\nMissing Unit Prices:")
print(missing_prices)

# Check invalid date records
print("\nRecords with Invalid Dates:")
print(clean_df[clean_df["date"].isna()])

# Check missing price records
print("\nRecords with Missing Prices:")
print(clean_df[clean_df["unit_price"].isna()])



# --------------------------------
# FINAL DATA CLEANING PROCESS
# --------------------------------

# Keep exact duplicate records for audit evidence
duplicates_df = df[df.duplicated(keep="first")].copy()

# Remove exact duplicates
clean_df = df.drop_duplicates().copy()

# Convert date column
clean_df["date"] = pd.to_datetime(
    clean_df["date"],
    errors="coerce"
)

# Identify records with data quality problems
invalid_date_mask = clean_df["date"].isna()
missing_price_mask = clean_df["unit_price"].isna()

# Combine both problems
quarantine_mask = invalid_date_mask | missing_price_mask

# Save problematic records separately
quarantine_df = clean_df[quarantine_mask].copy()

# Keep only valid records
final_df = clean_df[~quarantine_mask].copy()

# Standardize text columns
final_df["region"] = final_df["region"].str.strip().str.title()

final_df["category"] = (
    final_df["category"]
    .str.strip()
    .str.title()
)

# Calculate transaction sales value
import numpy as np

final_df["transaction_value"] = np.where(
    final_df["returned"] == 0,
    final_df["quantity"] * final_df["unit_price"],
    0
)

# Save output files
final_df.to_csv(
    "cleaned_retail_sales.csv",
    index=False
)

quarantine_df.to_csv(
    "quarantined_records.csv",
    index=False
)

duplicates_df.to_csv(
    "removed_exact_duplicates.csv",
    index=False
)

# Create data quality summary
summary = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Exact Duplicates Removed",
        "Records After Deduplication",
        "Invalid Dates",
        "Missing Unit Prices",
        "Quarantined Records",
        "Clean Records"
    ],
    "Count": [
        len(df),
        len(duplicates_df),
        len(clean_df),
        invalid_date_mask.sum(),
        missing_price_mask.sum(),
        len(quarantine_df),
        len(final_df)
    ]
})

summary.to_csv(
    "data_quality_summary.csv",
    index=False
)

print("\nFINAL CLEANING RESULTS")
print(summary)

print("\nFinal Dataset Shape:")
print(final_df.shape)

print("\nQuarantined Dataset Shape:")
print(quarantine_df.shape)

print("\nFiles successfully generated!")


# FINAL VALIDATION

print("\n--- DATA VALIDATION ---")

# Check duplicate records
print("Duplicates in clean data:",
      final_df.duplicated().sum())

# Check missing unit prices
print("Missing prices in clean data:",
      final_df["unit_price"].isna().sum())

# Check invalid dates
print("Invalid dates in clean data:",
      final_df["date"].isna().sum())

# Check row reconciliation
print("Total reconciliation:",
      len(final_df) + len(quarantine_df)
      + len(duplicates_df))

print("Original row count:", len(df))

# Check transaction value
print("Missing transaction values:",
      final_df["transaction_value"].isna().sum())

# Check returned transactions
print("Returned records with non-zero value:",
      (final_df.loc[final_df["returned"] == 1,
                   "transaction_value"] != 0).sum())

# Check categories
print("Final category labels:")
print(final_df["category"].unique())

print("\nValidation completed!")