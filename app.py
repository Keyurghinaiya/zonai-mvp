import streamlit as st
from scripts.get_zone import (
    load_zoning_data,
    load_address_points,
    get_point_from_address,
    find_zone_by_point
)
from scripts.zoning_regulations import HALIFAX_ZONING_REGULATIONS
from scripts.initialize_regulations import initialize_all

# Initialize zoning regulations
initialize_all()

st.title("HRM Address-to-Zoning Lookup")

address_input = st.text_input("Enter civic address (e.g., '123 Main Street')")

if address_input:
    zoning_gdf = load_zoning_data()
    address_gdf = load_address_points()
    point = get_point_from_address(address_input, address_gdf)

    if point:
        zone_info = find_zone_by_point(point, zoning_gdf)
        
        st.write("### Basic Zoning Information")
        st.json(zone_info)
        
        # Display detailed zoning regulations if available
        zone_code = zone_info.get("Zone Code")
        if zone_code:
            st.write("### Detailed Zoning Regulations")
            
            if zone_code in HALIFAX_ZONING_REGULATIONS:
                zone_regulations = HALIFAX_ZONING_REGULATIONS[zone_code].to_dict()
                
                # Display each regulation section in an organized way
                if zone_regulations['permitted_uses']:
                    st.write("#### Permitted Uses")
                    for category, uses in zone_regulations['permitted_uses'].items():
                        st.write(f"**{category.title()}:**")
                        st.write(", ".join(uses))
                
                if zone_regulations['height_limit']:
                    st.write("#### Height Limit")
                    st.write(zone_regulations['height_limit'])
                
                if any(v for v in zone_regulations['setbacks'].values()):
                    st.write("#### Setbacks")
                    for direction, value in zone_regulations['setbacks'].items():
                        if value:
                            st.write(f"**{direction.title()}:** {value}")
                
                if zone_regulations['lot_coverage']:
                    st.write("#### Lot Coverage")
                    st.write(f"{int(zone_regulations['lot_coverage'] * 100)}%")
                
                if zone_regulations['floor_area_ratio']:
                    st.write("#### Floor Area Ratio (FAR)")
                    st.write(zone_regulations['floor_area_ratio'])
                
                if zone_regulations['parking_requirements']:
                    st.write("#### Parking Requirements")
                    for use_type, requirement in zone_regulations['parking_requirements'].items():
                        st.write(f"**{use_type.title()}:** {requirement}")
            else:
                st.info(f"Detailed zoning regulations not available for zone {zone_code}. We are working on adding more zones to our database.")
    else:
        st.error("Address not found.")

