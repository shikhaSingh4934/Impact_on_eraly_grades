import geopandas as gpd
from shapely.geometry import Point

def points_to_gdf(df, lat, lon, crs="EPSG:4326"):
    geometry = [Point(xy) for xy in zip(df[lon], df[lat])]
    return gpd.GeoDataFrame(df, geometry=geometry, crs=crs)

def spatial_join(points_gdf, tracts_gdf):
    points_gdf = points_gdf.to_crs(tracts_gdf.crs)
    joined = gpd.sjoin(points_gdf, tracts_gdf, how="left", predicate="within")
    return joined
