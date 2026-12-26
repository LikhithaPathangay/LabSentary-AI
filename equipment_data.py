
EQUIPMENT_CATEGORIES = {
    "Microscope": [
        "Blurry image",
        "Light not working",
        "Focus adjustment problem",
        "Stage movement problem"
    ],
    "Centrifuge": [
        "Excessive vibration",
        "Unusual noise",
        "Not rotating",
        "Lid or safety lock problem"
    ],
    "Autoclave": [
        "Temperature not reaching target",
        "Pressure issue",
        "Steam leakage",
        "Cycle not completing"
    ],
    "Incubator": [
        "Temperature fluctuation",
        "Humidity problem",
        "Power failure",
        "Display malfunction"
    ],
    "Spectrophotometer": [
        "Incorrect readings",
        "Lamp failure",
        "Calibration problem",
        "Display error"
    ],
    "Other": [
        "Unexpected behavior",
        "Power issue",
        "Unusual noise",
        "Other problem"
    ]
}

def get_equipment_names():
    return list(EQUIPMENT_CATEGORIES.keys())

def get_common_issues(equipment):
    return EQUIPMENT_CATEGORIES.get(
        equipment, ["Other problem"]
    )
