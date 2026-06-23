import sqlite3
import pandas as pd

def get_machine_counts():

    conn = sqlite3.connect("database/alarms.db")

    query = """
    SELECT machine,
           COUNT(*) AS stop_count
    FROM machine_stops
    GROUP BY machine
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df