import sqlite3
import random
from datetime import datetime, timedelta
import os

conn = sqlite3.connect("data/machines.db")
c = conn.cursor()

# Create table
c.execute("""
CREATE TABLE IF NOT EXISTS machine_data (
    id INTEGER PRIMARY KEY,
    machine_id TEXT,
    timestamp TEXT,
    cycle_time REAL,
    temperature REAL,
    vibration REAL,
    torque REAL,
    status TEXT
)
""")

# Machines
machines = ["M1", "M2", "M3"]

start = datetime(2026, 1, 1)

# Generation sintethic data
for i in range(500):  # 500 registers/machines
    for machine in machines:
        ts = start + timedelta(seconds=i * 60)  # one register by minute

        # Cycle time centered at 5 s, with small deviation 
        cycle = random.normalvariate(5.0, 0.1)  # std small enough to be consistent

        # Machines parameters
        temp = random.normalvariate(70, 2)
        vibration = random.normalvariate(2, 0.4)
        torque = random.normalvariate(50, 5)
        status = "OK"

        c.execute("""
            INSERT INTO machine_data
            (machine_id, timestamp, cycle_time, temperature, vibration, torque, status)
            VALUES (?,?,?,?,?,?,?)
        """, (machine, ts, cycle, temp, vibration, torque, status))

conn.commit()
conn.close()

print("Synthetic machine database created with KPIs calculables")