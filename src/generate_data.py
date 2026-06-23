import pandas as pd
import random
from datetime import datetime, timedelta


# -----------------------------
# 1. Create alarm mapping data
# -----------------------------

alarm_mapping = [
    {"bit": 0, "alarm_tag": "ESTOP", "alarm_description": "Emergency Stop", "priority": "Critical"},
    {"bit": 1, "alarm_tag": "MOTOR_TRIP", "alarm_description": "Motor Overload Trip", "priority": "Critical"},
    {"bit": 2, "alarm_tag": "LOW_AIR", "alarm_description": "Low Air Pressure", "priority": "High"},
    {"bit": 3, "alarm_tag": "GUARD_OPEN", "alarm_description": "Guard Door Open", "priority": "High"},
    {"bit": 4, "alarm_tag": "VFD_FAULT", "alarm_description": "VFD Fault", "priority": "Critical"},
    {"bit": 5, "alarm_tag": "JAM_DETECTED", "alarm_description": "Product Jam Detected", "priority": "High"},
    {"bit": 6, "alarm_tag": "SENSOR_FAULT", "alarm_description": "Sensor Fault", "priority": "Medium"},
    {"bit": 7, "alarm_tag": "LOW_LEVEL", "alarm_description": "Low Product Level", "priority": "Medium"},
]

mapping_df = pd.DataFrame(alarm_mapping)

mapping_df.to_csv("data/alram_mapping.csv", index=False)


# -----------------------------
# 2. Create machine stop events
# -----------------------------

machines = [
    "Filler_01",
    "Filler_02",
    "Filler_03",
    "Mixer_01",
    "Conveyor_01"
]

possible_alarm_words = [
    1,      # bit 0
    2,      # bit 1
    4,      # bit 2
    8,      # bit 3
    16,     # bit 4
    32,     # bit 5
    64,     # bit 6
    128,    # bit 7
    10,     # bits 1 and 3
    20,     # bits 2 and 4
    40,     # bits 3 and 5
    68,     # bits 2 and 6
    130     # bits 1 and 7
]

start_time = datetime(2026, 1, 1, 8, 0, 0)

machine_stops = []

for i in range(1000):
    timestamp = start_time + timedelta(minutes=random.randint(1, 60 * 24 * 30))

    machine_stops.append(
        {
            "timestamp": timestamp,
            "machine": random.choice(machines),
            "alarm_word_dint": random.choice(possible_alarm_words),
            "scan_time_ms": 5
        }
    )

stops_df = pd.DataFrame(machine_stops)

stops_df = stops_df.sort_values("timestamp")

stops_df.to_csv("data/machine_stops.csv", index=False)

print("Generated alram_mapping.csv")
print("Generated machine_stops.csv with", len(stops_df), "records")