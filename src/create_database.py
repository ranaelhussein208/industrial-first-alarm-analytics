import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("database/alarms.db")

# Read CSV files
stops_df = pd.read_csv("data/machine_stops.csv")
mapping_df = pd.read_csv("data/alram_mapping.csv")

# Write tables to SQLite
stops_df.to_sql(
    "machine_stops",
    conn,
    if_exists="replace",
    index=False
)

mapping_df.to_sql(
    "alram_mapping",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Database created successfully")