SEVERITY_KEYWORDS = {
    "critical": ["collapse", "trapped", "casualties", "deaths", "explosion", "tsunami", "major earthquake"],
    "high": ["flood", "fire", "earthquake", "cyclone", "landslide", "submerged", "injured", "evacuate"],
    "medium": ["waterlogging", "smoke", "minor", "tremor", "warning", "damage"],
    "low": ["drizzle", "light rain", "minor crack", "no injuries"]
}

DISASTER_BASE_SCORE = {
    "Flood": 3, "Earthquake": 4, "Fire": 3, "Cyclone": 4,
    "Landslide": 3, "Tsunami": 5, "Wildfire": 4, "Other": 2
}


def predict_severity(disaster_type: str, description: str):
    text = (description or "").lower()
    score = DISASTER_BASE_SCORE.get(disaster_type, 2)

    for level, keywords in SEVERITY_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                score += {"critical": 4, "high": 3, "medium": 1, "low": -1}[level]

    if score >= 8:
        level = "Critical"
    elif score >= 5:
        level = "High"
    elif score >= 3:
        level = "Medium"
    else:
        level = "Low"

    guidance = SAFETY_GUIDANCE.get(disaster_type, GENERIC_GUIDANCE).get(level, GENERIC_GUIDANCE["Medium"])
    return level, guidance


SAFETY_GUIDANCE = {
    "Flood": {
        "Critical": "Evacuate immediately to higher ground. Avoid flooded roads and electrical lines. Call emergency services now.",
        "High": "Move to higher ground and avoid flooded roads. Keep away from drains and electrical poles.",
        "Medium": "Avoid low-lying areas, monitor water levels, and keep emergency supplies ready.",
        "Low": "Stay alert, avoid unnecessary travel through waterlogged areas."
    },
    "Fire": {
        "Critical": "Evacuate the building immediately. Do not use elevators. Call fire services and stay low to avoid smoke.",
        "High": "Alert everyone nearby, move away from the fire source, and call the fire department.",
        "Medium": "Keep a safe distance, ensure fire exits are clear, and monitor the situation.",
        "Low": "Stay cautious and report to local authorities."
    },
    "Earthquake": {
        "Critical": "Drop, cover, and hold on. Move to open ground away from buildings once shaking stops.",
        "High": "Stay away from windows and heavy objects. Move to an open area if safe.",
        "Medium": "Check for structural damage and stay alert for aftershocks.",
        "Low": "Remain calm, minor tremor detected, no immediate action needed."
    }
}

GENERIC_GUIDANCE = {
    "Critical": "This is a critical emergency. Evacuate the area immediately and contact emergency services.",
    "High": "This is a high-severity incident. Move to safety and alert nearby authorities.",
    "Medium": "Monitor the situation closely and follow local safety advisories.",
    "Low": "Low risk detected. Stay informed and follow standard safety precautions."
}