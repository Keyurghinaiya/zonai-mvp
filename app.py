import streamlit as st
from scripts.get_zone import (
    load_zoning_data,
    load_address_points,
    get_point_from_address,
    find_zone_by_point
)

st.title("HRM Address-to-Zoning Lookup")

address_input = st.text_input("Enter civic address (e.g., '123 Main Street')")

if address_input:
    zoning_gdf = load_zoning_data()
    address_gdf = load_address_points()
    point = get_point_from_address(address_input, address_gdf)

    if point:
        zone_info = find_zone_by_point(point, zoning_gdf)
        st.write("### Zoning Information")
        st.json(zone_info)
    else:
        st.error("Address not found.")

