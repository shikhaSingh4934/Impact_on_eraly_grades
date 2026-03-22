# Methodology

## 1. Data Processing

### Raw Data Sources
- Census tract shapefiles
- Grade 3 ELA performance
- Kindergarten ELA performance
- Crime incidents
- Housing code violations

### Cleaning and Transformation
- Standardized tract identifiers across datasets
- Converted point data (crime and violations) to geospatial format using `GeoDataFrame`
- Performed spatial joins to associate points with census tracts
- Calculated derived metrics:
  - Crime per student
  - Housing violations per student
  - Poverty-adjusted ELA proficiency
- Handled missing values and ensured consistency in numeric types

### Aggregation
- Grouped metrics by tract for tract-level analysis
- Merged datasets to create a unified analysis-ready dataset

---

## 2. Analysis Pipeline

- `main.py` orchestrates the entire workflow
- Modular design:
  - `load_data.py` — load raw CSV and shapefiles
  - `clean_data.py` — cleaning and standardization
  - `spatial_join.py` — convert points to GeoDataFrame and join with tracts
  - `metrics.py` — aggregation and derived calculations
- Pipeline runs reproducibly, with minimal manual intervention

---

## 3. LLM Integration

- LLMs used to generate:
  - Summaries of tract-level metrics
  - Insights for stakeholders
- Validation:
  - All LLM outputs cross-checked against aggregated metrics
  - Ensured accuracy and highlighted uncertainty in narratives

---

## 4. Statistical Methods

- Descriptive statistics for each tract
- Correlation analysis between educational outcomes and environmental factors
- Visualizations:
  - Choropleth maps
  - Bar charts
  - Scatter plots

---

## 5. Limitations

- Some tracts have missing or suppressed student data
- Crime and violation data may not be temporally aligned with educational outcomes
- Aggregated metrics may hide intra-tract variation

---

## 6. Tools and Libraries

- Python 3.11
- pandas, geopandas, matplotlib, seaborn
- Jupyter notebooks for exploration
- pyogrio for shapefile reading