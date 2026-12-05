import os
import pandas as pd

DATA_PATH = "data/HHS_Unaccompanied_Alien_Children_Program.csv"

def load_data():
    if not os.path.exists(DATA_PATH):
        print("Dataset not found!")
        return None

    df = pd.read_csv(DATA_PATH)

    print("\nDataset Loaded Successfully!")
    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    return df


if __name__ == "__main__":
    df = load_data()