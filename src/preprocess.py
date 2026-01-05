import pandas as pd

def preprocess(df):
    # Clean column names (remove spaces)
    df.columns = df.columns.str.strip()

    # Convert Date column to datetime
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')

    # Drop rows with missing Date
    df = df.dropna(subset=['Date'])

    return df
