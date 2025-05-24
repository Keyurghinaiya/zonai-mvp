import streamlit as st
from scripts.get_zone import (
    load_zoning_data,
    load_address_points,
    get_point_from_address,
    find_zone_by_point
)

st.set_page_config(page_title="ZonAI – Address Lookup", layout="centered")

st.title("ZonAI – Zoning Lookup from Address")

# Load data
zoning_gdf = load_zoning_data()
address_gdf = load_address_points()

# User inputs address
address_input = st.text_input("Enter Civic Address (e.g., 123 Main St)")

if st.button("Find Zoning"):
    point_geom = get_point_from_address(address_input, address_gdf)
    
    if point_geom:
        result = find_zone_by_point(point_geom, zoning_gdf)
        if "error" in result:
            st.error(result["error"])
        else:
            st.success("Zoning Details:")
            for k, v in result.items():
                st.write(f"**{k}:** {v}")
    else:
        st.warning("Address not found. Please check your spelling or try another.")
print(address_gdf.columns)

