# Technical Documentation

## 1. Architecture Overview
- The project follows a **modular pipeline architecture**:
  - **Data Acquisition**: Load CSVs and shapefiles (`load_data.py`)
  - **Data Cleaning**: Standardize columns, fix types, handle missing data (`clean_data.py`)
  - **Spatial Processing**: Convert point data to GeoDataFrame and join with census tracts (`spatial_join.py`)
  - **Metrics & Aggregation**: Compute derived metrics like crime per student (`metrics.py`)
  - **Pipeline Orchestration**: `main.py` executes the full pipeline
- All outputs stored in memory or optionally written to CSV/GeoPackage for further analysis

### Data Flow Diagram

```bash
Raw Data (CSV/Shapefile)
↓
load_data.py → clean_data.py → spatial_join.py → metrics.py → Analysis & Visualization
```


---

## 2. Development Setup

### Requirements
- Python 3.11
- Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

## Folder Strcture
```bash
project_root/
├── src/                    
│   ├── main.py
│   ├── load_data.py
│   ├── clean_data.py
│   ├── spatial_join.py
│   └── metrics.py
├── data/                   
├── notebooks/              
├── venv/                   
├── README.md
├── METHODOLOGY.md
└── TECHNICAL.md
``` 

## 3. Code Organization
- main.py: Pipeline orchestration
- load_data.py: Functions to load all raw datasets
- clean_data.py: Data cleaning and transformation functions
- spatial_join.py: Convert points to geospatial format and join with tracts
- metrics.py: Compute and aggregate tract-level metrics


## 4. Functions
- load_tracts(), load_grade3(), load_kindergarten(), load_crime(), load_violations()
- clean_grade_data(df, tract_col), clean_crime(df), clean_violations(df)
- points_to_gdf(df, lat_col, lon_col), spatial_join(points_gdf, tracts_gdf)
- aggregate_counts(df, tract_col='tract')

## 5. Testing Instructions
Run pipeline and verify outputs:
```bash
python src/main.py
```
- Check that all derived metrics (crime per student, poverty-adjusted ELA, violations per student) are generated without errors
- Validate spatial joins by inspecting tract column in outputs

## 6. Deployment Guide
- Pipeline can be deployed locally using Python
- Ensure data/raw/ contains all required datasets
- Optionally, package as a Docker container for reproducible deployment (future enhancement)