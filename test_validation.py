
import pandas as pd

print("STARTING VALIDATION TESTS")

# TEST 1: Empty dataset
print("\nTEST 1: Empty Dataset")

empty_df = pd.DataFrame(columns=[
    "order_id", "date", "region", "category",
    "quantity", "unit_price", "unit_cost", "returned"
])

empty_clean_df = empty_df.drop_duplicates()

assert len(empty_clean_df) == 0

print("Expected: 0 records")
print("Observed:", len(empty_clean_df))
print("Status: PASS")


# TEST 2: Invalid date and missing price
print("\nTEST 2: Constraint Violation")

test_df = pd.DataFrame({
    "order_id": ["TEST-001"],
    "date": ["invalid-date"],
    "region": ["North"],
    "category": ["Office"],
    "quantity": [2],
    "unit_price": [None],
    "unit_cost": [50.0],
    "returned": [0]
})

test_df["date"] = pd.to_datetime(
    test_df["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

invalid_date_mask = test_df["date"].isna()
missing_price_mask = test_df["unit_price"].isna()

quarantine_mask = invalid_date_mask | missing_price_mask

quarantine_df = test_df[quarantine_mask]
accepted_df = test_df[~quarantine_mask]

assert len(quarantine_df) == 1
assert len(accepted_df) == 0

print("Expected: Invalid record quarantined")
print("Observed: Quarantined =", len(quarantine_df))
print("Observed: Accepted =", len(accepted_df))
print("Status: PASS")


print("\nALL TESTS COMPLETED")
