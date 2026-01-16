from load_data import *
from clean_data import *
from spatial_join import *
from metrics import *

def run_pipeline():
    tracts = load_tracts()

    grade3 = clean_grade_data(load_grade3(), "Census_Tract")
    kinder = clean_grade_data(load_kindergarten(), "Cnss_Tr")

    crime = clean_crime(load_crime())
    violations = clean_violations(load_violations())

    crime_gdf = points_to_gdf(crime, "LAT", "LONG")
    violations_gdf = points_to_gdf(violations, "Latitude", "Longitude")

    crime_joined = spatial_join(crime_gdf, tracts)
    violations_joined = spatial_join(violations_gdf, tracts)

    crime_counts = aggregate_counts(crime_joined)
    violation_counts = aggregate_counts(violations_joined)

    print("Pipeline completed successfully.")

if __name__ == "__main__":
    run_pipeline()
