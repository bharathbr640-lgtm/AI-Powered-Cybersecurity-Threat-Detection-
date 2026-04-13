import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

def load_data():
    df1 = pd.read_csv("data/dataset.csv")
    df2 = pd.read_csv("data/dataset1.csv")

    df1.columns = df1.columns.str.strip()
    df2.columns = df2.columns.str.strip()

    df = pd.concat([df1, df2], ignore_index=True)

    # Remove duplicate columns if any
    df = df.loc[:, ~df.columns.duplicated()]

    return df


def preprocess_data(df):
    df.columns = df.columns.str.strip()

    # Replace infinity
    df.replace([np.inf, -np.inf], np.nan, inplace=True)

    # Fill missing instead of dropping
    df = df.fillna(0)

    selected_features = [
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Total Length of Fwd Packets",
    "Flow Bytes/s",
    "Flow Packets/s",
    "Label"
]
    # Keep only existing columns
    df = df[[col for col in selected_features if col in df.columns]]

    # Convert label
    df['Label'] = df['Label'].apply(lambda x: 0 if x == 'BENIGN' else 1)

    X = df.drop('Label', axis=1)
    y = df['Label']

    return train_test_split(X, y, test_size=0.2, random_state=42)