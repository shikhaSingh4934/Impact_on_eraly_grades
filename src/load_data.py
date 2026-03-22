from pathlib import Path
import pandas as pd
import geopandas as gpd

# This gets project root automatically
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "raw"

def load_grade3():
    return pd.read_csv(DATA_DIR / "grade3_ela.csv")

def load_kindergarten():
    return pd.read_csv(DATA_DIR / "kindergarten_ela.csv")

def load_crime():
    return pd.read_csv(DATA_DIR / "crime.csv")

def load_violations():
    return pd.read_csv(DATA_DIR / "code_violations.csv")

def load_tracts():
    gdf = gpd.read_file(DATA_DIR / "census_tracts" / "tracts.shp")

    # Convert to string (handles 5.01 etc.)
    gdf["tract"] = gdf["NAME20"].astype(str).str.strip()

    return gdf