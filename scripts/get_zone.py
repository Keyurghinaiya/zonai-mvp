import geopandas as gpd
from shapely.geometry import Point

# Load zoning polygon data and ensure it's in EPSG:4326 (WGS 84)
def load_zoning_data(filepath="data/ZoningHalifax.geojson"):
    gdf = gpd.read_file(filepath)
    return gdf.to_crs(epsg=8083)

# Load HRM civic address points and ensure they're in EPSG:4326
def load_address_points(filepath="data/HRM_CivicAddresses.geojson"):
    gdf = gpd.read_file(filepath)
    gdf["normalized"] = gdf["CIVIC_ADDR"].str.strip().str.lower()
    return gdf.to_crs(epsg=8083)

# Get Point from Address
def get_point_from_address(address_str, address_gdf):
    address_str = address_str.strip().lower()
    matched = address_gdf[address_gdf["normalized"] == address_str]

    if matched.empty:
        return None
    return matched.iloc[0].geometry

# Find zoning polygon based on point geometry
def find_zone_by_point(point_geom, zoning_gdf):
    matched = zoning_gdf[zoning_gdf.contains(point_geom)]
    if not matched.empty:
        zone = matched.iloc[0]
        return {
            "Zone Code": zone.get("Zone", "Unknown")
        }
    return {"error": "No zone found at this location"}
