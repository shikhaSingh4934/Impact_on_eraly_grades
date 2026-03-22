# Impact on Early Grades: Education, Crime, and Housing Analysis

## 📌 Project Overview
This project analyzes the relationship between early-grade educational outcomes (Kindergarten and Grade 3 ELA proficiency) and neighborhood-level factors such as crime and housing code violations in Syracuse, NY.

The goal is to identify patterns across census tracts to better understand how environmental and socio-economic conditions may impact early education outcomes.

---

## 📊 Data Sources
- Census Tract Boundaries (Onondaga County)
- Grade 3 ELA Performance Data
- Kindergarten ELA Performance Data
- Crime Incident Data
- Housing Code Violations Data

---

## ⚙️ Pipeline Overview
The project implements a reproducible data pipeline:

1. Load raw datasets (CSV + shapefiles)
2. Clean and standardize data (tract-level alignment)
3. Convert point data (crime, violations) to geospatial format
4. Perform spatial joins with census tracts
5. Aggregate metrics at tract level
6. Merge datasets for analysis

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone <your-repo-link>
cd Impact_on_eraly_grades
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```
### 4. Run Pipeline
```bash
cd src
python main.py
```
## 📈 Key Outputs
- Aggregated tract-level dataset
- Crime and violation counts per tract
- Merged dataset with education performance
- Visualizations (in notebooks)

## 🤖 LLM Usage
LLMs were used to:
- Generate narrative insights from analysis
- Suggest hypotheses and interpretations
Outputs were validated against actual computed metrics to ensure accuracy.

## ⚠️ Limitations
- Missing or suppressed student counts in some tracts
- Temporal mismatch across datasets
- Aggregation may hide intra-tract variation

## 📌 Future Improvements
- Add interactive dashboard (Streamlit)
- Include more socio-economic variables
- Improve temporal alignment of datasets
