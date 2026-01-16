import pandas as pd
import geopandas as gpd
from pathlib import Path

DATA_DIR = Path("data/raw")

def load_grade3():
    return pd.read_csv(DATA_DIR / "grade3_ela.csv")

def load_kindergarten():
    return pd.read_csv(DATA_DIR / "kindergarten_ela.csv")

def load_crime():
    return pd.read_csv(DATA_DIR / "crime.csv")

def load_violations():
    return pd.read_csv(DATA_DIR / "code_violations.csv")

def load_tracts():
    return gpd.read_file(DATA_DIR / "census_tracts/tracts.shp")
