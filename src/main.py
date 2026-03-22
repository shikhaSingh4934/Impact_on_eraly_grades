from load_data import *
from clean_data import *
from spatial_join import *
from metrics import *

def run_pipeline():
    print("Loading data...")
    tracts = load_tracts()
    grade3 = load_grade3()
    crime = load_crime()
    violations = load_violations()
    print("Cleaning data...")
    grade3 = clean_grade_data(grade3, "Cnss_Tr")
    crime = clean_crime(crime)
    violations = clean_violations(violations)

    print("Spatial joins...")
    crime_gdf = points_to_gdf(crime, "LAT", "LONG")
    violations_gdf = points_to_gdf(violations, "Latitude", "Longitude")

    crime_joined = spatial_join(crime_gdf, tracts)
    violations_joined = spatial_join(violations_gdf, tracts)

    print("Aggregating...")
    crime_counts = aggregate_counts(crime_joined)
    violation_counts = aggregate_counts(violations_joined)

    print("Merging datasets...")
    final = grade3.merge(crime_counts, on="tract", how="left")
    final = final.merge(violation_counts, on="tract", how="left")

    print("Done. Sample output:")
    print(final.head())

if __name__ == "__main__":
    run_pipeline()