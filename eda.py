
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Dataset path
DATA_PATH = "data/HHS_Unaccompanied_Alien_Children_Program.csv"

# Create output folder
os.makedirs("outputs/graphs", exist_ok=True)
os.makedirs("outputs/reports", exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

print("\n========== EDA STARTED ==========")

# 1. Dataset overview
print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. First 5 Records:")
print(df.head())

# 2. Column information
print("\n3. Dataset Information:")
df.info()

# 3. Missing values
print("\n4. Missing Values:")
missing = df.isnull().sum()
print(missing)

# 4. Duplicate records
print("\n5. Duplicate Records:")
print(df.duplicated().sum())

# 5. Statistical summary
print("\n6. Statistical Summary:")
print(df.describe(include="all").to_string())

# 6. Missing values graph
plt.figure(figsize=(12, 6))
sns.heatmap(df.isnull(), cbar=False)
plt.title("Missing Values Analysis")
plt.tight_layout()
plt.savefig("outputs/graphs/missing_values.png")
plt.close()

# 7. Numeric columns distribution
numeric_columns = df.select_dtypes(include="number").columns

if len(numeric_columns) > 0:
    df[numeric_columns].hist(figsize=(14, 10))
    plt.tight_layout()
    plt.savefig("outputs/graphs/numeric_distributions.png")
    plt.close()

# 8. Save missing values report
missing.to_csv("outputs/reports/missing_values_report.csv")

print("\n========== EDA COMPLETED ==========")
print("Graphs saved in outputs/graphs/")
print("Reports saved in outputs/reports/")
