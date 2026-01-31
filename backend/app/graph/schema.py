# backend/app/graph/schema.py
ALLOWED_NODE_TYPES = {
    "Equipment": ["Tank", "Pump", "Vessel"],
    "Instrument": ["FE", "FT", "FIC", "FS", "FQ"],
    "Valve": ["Control Valve", "Gate Valve"],
    "Alarm": ["FAL", "LAL", "HAL"]
}

ALLOWED_RELATIONSHIPS = {
    "MEASURES",
    "CONTROLS",
    "FEEDS",
    "TRIGGERS",
    "DISPLAYS",
    "SETPOINT_INPUT"
}
