import pandas as pd

def clean_grade_data(df, tract_col):
    df = df.copy()
    df.columns = df.columns.str.strip()
    df.rename(columns={tract_col: "tract"}, inplace=True)
    # Convert to string (NOT int)
    df["tract"] = df["tract"].astype(str).str.strip()

    return df

def clean_crime(df):
    df = df.copy()
    df["DATEEND"] = pd.to_datetime(df["DATEEND"], errors="coerce")
    return df.dropna(subset=["LAT", "LONG"])

def clean_violations(df):
    df = df.copy()
    df["violation_date"] = pd.to_datetime(df["violation_date"], errors="coerce")
    return df.dropna(subset=["Latitude", "Longitude"])
