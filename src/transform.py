import pandas as pd
import os

def load_data(path):
    return pd.read_json(path)

def clean_data(df):
    df = df.dropna()  # Eliminar filas con valores nulos
    df["amount"] = df["amount"].astype(float)  # Asegurar que 'amount' sea float
    df["timestamp"] = pd.to_datetime(df["timestamp"])  # Convertir 'timestamp' a datetime
    return df

def feature_engineering(df):
    df["month"] = df["timestamp"].dt.month
    df["day_of_week"] = df["timestamp"].dt.day_name()
    df["is_weekend"] = df["day_of_week"].isin(["Saturday", "Sunday"])
    return df


def save_data(df, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_csv(path, index=False)

    