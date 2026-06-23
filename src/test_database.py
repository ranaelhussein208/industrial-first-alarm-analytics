import sqlite3
import pandas as pd

conn = sqlite3.connect("database/alarms.db")

df = pd.read_sql(
    "SELECT * FROM machine_stops",
    conn
)

print(df)

conn.close()