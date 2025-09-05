import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    # Fill missing values with median for numeric, mode for categorical
    for col in df.columns:
        if df[col].dtype in ['float64', 'int64']:
            df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].fillna(df[col].mode()[0])
    # Remove duplicates
    df = df.drop_duplicates()
    return df