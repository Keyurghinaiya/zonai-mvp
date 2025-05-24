"""
Halifax Regional Centre Land Use By-law Zoning Regulations
This module contains structured zoning regulations parsed from the Halifax Regional Centre Land Use By-law.
"""

from typing import Dict, List, Optional, Union

# Type definitions for better code organization
PermittedUse = Dict[str, List[str]]  # Category: [uses]
Setback = Dict[str, Union[float, str]]  # Direction: measurement
ParkingReq = Dict[str, Union[float, str]]  # Use type: requirement
BonusZoning = Dict[str, Union[str, float]]  # Requirement type: value

class ZoneRegulation:
    def __init__(self, zone_code: str):
        self.zone_code = zone_code
        self.permitted_uses: PermittedUse = {}
        self.height_limit: Optional[Union[float, str]] = None
        self.setbacks: Setback = {
            "front": None,
            "side": None,
            "rear": None
        }
        self.lot_coverage: Optional[float] = None
        self.floor_area_ratio: Optional[float] = None
        self.parking_requirements: ParkingReq = {}
        self.max_building_dimensions: Dict[str, Union[float, str]] = {
            "length": None,
            "width": None,
            "footprint": None
        }
        self.amenity_space: Dict[str, Union[float, str]] = {
            "required_area": None,
            "type": None
        }
        self.bonus_zoning: Optional[BonusZoning] = None

    def to_dict(self) -> dict:
        """Convert the zone regulation to a dictionary format."""
        return {
            "zone_code": self.zone_code,
            "permitted_uses": self.permitted_uses,
            "height_limit": self.height_limit,
            "setbacks": self.setbacks,
            "lot_coverage": self.lot_coverage,
            "floor_area_ratio": self.floor_area_ratio,
            "parking_requirements": self.parking_requirements,
            "max_building_dimensions": self.max_building_dimensions,
            "amenity_space": self.amenity_space,
            "bonus_zoning": self.bonus_zoning
        }

# Example zone regulations (to be populated from PDF)
HALIFAX_ZONING_REGULATIONS: Dict[str, ZoneRegulation] = {
    "HR-1": ZoneRegulation("HR-1"),  # High-Rise 1
    "CEN-2": ZoneRegulation("CEN-2"),  # Centre 2
    "COR": ZoneRegulation("COR"),  # Corridor
    # Add more zones as needed
}

# Example of how to populate a zone (this is just a template, actual values need to be parsed from PDF)
def populate_hr1_example():
    hr1 = HALIFAX_ZONING_REGULATIONS["HR-1"]
    hr1.permitted_uses = {
        "residential": [
            "Multi-unit dwelling",
            "Secondary suite",
            "Home occupation"
        ],
        "commercial": [
            "Retail use",
            "Restaurant",
            "Office"
        ]
    }
    hr1.height_limit = "90 meters"
    hr1.setbacks = {
        "front": "3 meters",
        "side": "2.5 meters",
        "rear": "6 meters"
    }
    hr1.lot_coverage = 0.75  # 75%
    hr1.floor_area_ratio = 8.0
    hr1.parking_requirements = {
        "residential": "0.5 spaces per dwelling unit",
        "commercial": "1 space per 150m² of gross floor area"
    }
    hr1.max_building_dimensions = {
        "length": "65 meters",
        "width": "35 meters",
        "footprint": "1500 square meters"
    }
    hr1.amenity_space = {
        "required_area": "5 square meters per dwelling unit",
        "type": "mix of indoor and outdoor"
    }
    hr1.bonus_zoning = {
        "max_far_increase": 3.0,
        "eligible_benefits": [
            "affordable housing",
            "public art",
            "heritage conservation"
        ]
    }

def export_to_json(filepath: str = "data/zoning_regulations.json"):
    """Export all zoning regulations to a JSON file."""
    import json
    
    regulations_dict = {
        zone_code: zone.to_dict() 
        for zone_code, zone in HALIFAX_ZONING_REGULATIONS.items()
    }
    
    with open(filepath, 'w') as f:
        json.dump(regulations_dict, f, indent=2)

# Example usage:
if __name__ == "__main__":
    # Populate example data
    populate_hr1_example()
    
    # Export to JSON
    export_to_json() 