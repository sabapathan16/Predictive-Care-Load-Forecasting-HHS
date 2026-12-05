
import os
import pandas as pd

DATA_PATH = "data/HHS_Unaccompanied_Alien_Children_Program.csv"

os.makedirs("outputs/reports", exist_ok=True)

# Load original dataset
df = pd.read_csv(DATA_PATH)

print("DATA CLEANING STARTED")

# 1. Remove duplicate rows
print("\nDuplicates before cleaning:", df.duplicated().sum())
df = df.drop_duplicates()

# 2. Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# 3. Handle missing values
for column in df.columns:
    if df[column].isnull().any():
        if pd.api.types.is_numeric_dtype(df[column]):
            df[column] = df[column].fillna(df[column].median())
        else:
            df[column] = df[column].fillna("Unknown")

# 4. Check final missing values
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# 5. Save cleaned dataset
cleaned_path = "data/cleaned_dataset.csv"
df.to_csv(cleaned_path, index=False)

# 6. Save cleaning report
report = pd.DataFrame({
    "Column": df.columns,
    "Missing_Values_After_Cleaning": df.isnull().sum().values
})

report.to_csv(
    "outputs/reports/data_cleaning_report.csv",
    index=False
)

print("\nCleaned Dataset Shape:", df.shape)
print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")
print("Saved:", cleaned_path)
