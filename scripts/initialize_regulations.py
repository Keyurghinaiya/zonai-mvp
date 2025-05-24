from zoning_regulations import HALIFAX_ZONING_REGULATIONS, ZoneRegulation

def initialize_hr1():
    hr1 = ZoneRegulation("HR-1")
    hr1.permitted_uses = {
        "residential": [
            "Multi-unit dwelling",
            "Single-unit dwelling",
            "Semi-detached dwelling",
            "Townhouse dwelling",
            "Secondary suite",
            "Home occupation"
        ],
        "commercial": [
            "Retail use",
            "Restaurant",
            "Office",
            "Personal service use",
            "Medical clinic"
        ]
    }
    hr1.height_limit = "90 meters"
    hr1.setbacks = {
        "front": "3 meters",
        "side": "2.5 meters",
        "rear": "6 meters"
    }
    hr1.lot_coverage = 0.75
    hr1.floor_area_ratio = 8.0
    hr1.parking_requirements = {
        "residential": "0.5 spaces per dwelling unit",
        "commercial": "1 space per 150m² of gross floor area"
    }
    HALIFAX_ZONING_REGULATIONS["HR-1"] = hr1

def initialize_d():
    d_zone = ZoneRegulation("D")
    d_zone.permitted_uses = {
        "residential": [
            "Multi-unit dwelling",
            "Mixed-use building",
            "Home occupation"
        ],
        "commercial": [
            "Retail use",
            "Restaurant",
            "Office",
            "Hotel",
            "Cultural use"
        ]
    }
    d_zone.height_limit = "23 meters"
    d_zone.setbacks = {
        "front": "0 meters",
        "side": "0 meters",
        "rear": "3 meters"
    }
    d_zone.lot_coverage = 1.0
    d_zone.floor_area_ratio = 5.0
    d_zone.parking_requirements = {
        "residential": "1 space per dwelling unit",
        "commercial": "1 space per 100m² of gross floor area"
    }
    HALIFAX_ZONING_REGULATIONS["D"] = d_zone

def initialize_all():
    initialize_hr1()
    initialize_d()
    # Add more zone initializations here

if __name__ == "__main__":
    initialize_all() 