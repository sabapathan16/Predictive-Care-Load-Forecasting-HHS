
import pandas as pd

file_path = "data/cleaned_dataset.csv"

df = pd.read_csv(file_path)

print("\n========== DATASET DETAILS ==========")

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
for column in df.columns:
    print("-", column)

print("\nData Types:")
print(df.dtypes)

print("\nFirst 10 Records:")
print(df.head(10).to_string())

print("\n========== CHECK COMPLETED ==========")
