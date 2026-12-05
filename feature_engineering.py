
import os
import pandas as pd

DATA_PATH = "data/cleaned_dataset.csv"

os.makedirs("outputs/reports", exist_ok=True)

df = pd.read_csv(DATA_PATH)

print("FEATURE ENGINEERING STARTED")

print("\nAvailable Columns:")
print(df.columns.tolist())

# Identify date columns
date_columns = [
    col for col in df.columns
    if "date" in col.lower()
]

if not date_columns:
    print("\nNo date column found.")
    print("Please inspect your dataset columns.")

else:
    date_col = date_columns[0]

    df[date_col] = pd.to_datetime(
        df[date_col], errors="coerce"
    )

    df = df.dropna(subset=[date_col])

    # Extract date features
    df["year"] = df[date_col].dt.year
    df["month"] = df[date_col].dt.month
    df["quarter"] = df[date_col].dt.quarter
    df["day_of_week"] = df[date_col].dt.dayofweek

    # Save engineered dataset
    output_path = "data/feature_engineered_dataset.csv"
    df.to_csv(output_path, index=False)

    print("\nNew Features Created:")
    print(["year", "month", "quarter", "day_of_week"])

    print("\nFinal Dataset Shape:")
    print(df.shape)

    print("\nFEATURE ENGINEERING COMPLETED!")
    print("Saved:", output_path)
