
import os
import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = "data/cleaned_dataset.csv"

os.makedirs("outputs/graphs", exist_ok=True)
os.makedirs("outputs/reports", exist_ok=True)

df = pd.read_csv(DATA_PATH)

print("TIME SERIES ANALYSIS STARTED")

print("\nAvailable Columns:")
print(df.columns.tolist())

# Identify date columns
date_columns = []

for column in df.columns:
    if "date" in column.lower():
        date_columns.append(column)

print("\nPossible Date Columns:")
print(date_columns)

if len(date_columns) == 0:
    print("\nNo date column identified.")
    print("Please inspect your dataset columns.")
else:
    date_column = date_columns[0]

    df[date_column] = pd.to_datetime(
        df[date_column], errors="coerce"
    )

    df = df.dropna(subset=[date_column])

    df = df.sort_values(date_column)

    print("\nDate Range:")
    print(df[date_column].min())
    print(df[date_column].max())

    print("\nRecords by Year:")
    yearly_data = df.groupby(
        df[date_column].dt.year
    ).size()

    print(yearly_data)

    yearly_data.to_csv(
        "outputs/reports/yearly_records.csv"
    )

    plt.figure(figsize=(12, 6))
    yearly_data.plot(kind="line", marker="o")
    plt.title("Yearly Care Load Trend")
    plt.xlabel("Year")
    plt.ylabel("Number of Records")
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        "outputs/graphs/yearly_trend.png"
    )

    plt.close()

    print("\nTime Series Analysis Completed!")
