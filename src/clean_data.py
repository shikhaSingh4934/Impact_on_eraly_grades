import pandas as pd

def clean_grade_data(df, tract_col):
    df = df.copy()
    df.rename(columns={tract_col: "tract"}, inplace=True)
    df["tract"] = df["tract"].astype(int)
    return df

def clean_crime(df):
    df = df.copy()
    df["DATEEND"] = pd.to_datetime(df["DATEEND"], errors="coerce")
    return df.dropna(subset=["LAT", "LONG"])

def clean_violations(df):
    df = df.copy()
    df["violation_date"] = pd.to_datetime(df["violation_date"], errors="coerce")
    return df.dropna(subset=["Latitude", "Longitude"])
