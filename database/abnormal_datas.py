from datetime import timedelta
import sqlite3
import random
from datetime import datetime, timedelta
import os

conn = sqlite3.connect("../data/machines.db")
c = conn.cursor()

machine = "M9"
start = datetime.now()

test_data = [
    (machine, start + timedelta(minutes=0), 5.02, 76.8, 2.02, 49.8, "OK"),
    (machine, start + timedelta(minutes=1), 5.01, 77.1, 1.98, 50.2, "OK"),
    (machine, start + timedelta(minutes=2), 4.99, 76.5, 2.01, 50.0, "OK"),
    (machine, start + timedelta(minutes=3), 5.03, 77.4, 2.00, 49.9, "OK"),
    (machine, start + timedelta(minutes=4), 5.00, 76.9, 2.03, 50.1, "OK"),
    (machine, start + timedelta(minutes=5), 5.04, 77.2, 1.99, 49.7, "OK"),
    (machine, start + timedelta(minutes=6), 5.01, 76.7, 2.04, 50.3, "OK"),
    (machine, start + timedelta(minutes=7), 4.98, 77.0, 2.02, 49.8, "OK"),
    (machine, start + timedelta(minutes=8), 5.02, 76.6, 2.01, 50.0, "OK"),
    (machine, start + timedelta(minutes=9), 5.00, 77.3, 1.97, 49.9, "OK"),
    (machine, start + timedelta(minutes=10), 5.03, 76.8, 2.00, 50.4, "OK"),
    (machine, start + timedelta(minutes=11), 5.01, 77.1, 2.02, 49.6, "OK"),
]

for row in test_data:
    c.execute("""
        INSERT INTO machine_data
        (machine_id, timestamp, cycle_time, temperature, vibration, torque, status)
        VALUES (?,?,?,?,?,?,?)
    """, row)

print("Add anomalous data in M9: High Temperature")

machine = "M10"


test_data = [
    (machine, start + timedelta(minutes=0), 5.00, 70.1, 3.10, 50.0, "OK"),
    (machine, start + timedelta(minutes=1), 5.01, 69.9, 3.20, 49.8, "OK"),
    (machine, start + timedelta(minutes=2), 4.99, 70.0, 3.05, 50.2, "OK"),
    (machine, start + timedelta(minutes=3), 5.02, 70.2, 3.15, 49.9, "OK"),
    (machine, start + timedelta(minutes=4), 5.00, 69.8, 3.08, 50.1, "OK"),
    (machine, start + timedelta(minutes=5), 5.01, 70.1, 3.18, 49.7, "OK"),
    (machine, start + timedelta(minutes=6), 5.03, 70.0, 3.12, 50.0, "OK"),
    (machine, start + timedelta(minutes=7), 4.98, 69.9, 3.09, 50.3, "OK"),
]    

for row in test_data:
    c.execute("""
        INSERT INTO machine_data
        (machine_id, timestamp, cycle_time, temperature, vibration, torque, status)
        VALUES (?,?,?,?,?,?,?)
    """, row)

print("Add anomalous data in M10: High Vibration")


machine = "M11"


test_data = [
    (machine, start + timedelta(minutes=0), 5.00, 70.0, 2.00, 39.8, "OK"),
    (machine, start + timedelta(minutes=1), 5.02, 69.9, 2.02, 40.1, "OK"),
    (machine, start + timedelta(minutes=2), 4.99, 70.1, 1.98, 39.5, "OK"),
    (machine, start + timedelta(minutes=3), 5.01, 70.2, 2.01, 40.3, "OK"),
    (machine, start + timedelta(minutes=4), 5.00, 69.8, 2.00, 39.9, "OK"),
    (machine, start + timedelta(minutes=5), 5.03, 70.0, 2.03, 40.0, "OK"),
    (machine, start + timedelta(minutes=6), 4.98, 70.1, 1.99, 39.7, "OK"),
    (machine, start + timedelta(minutes=7), 5.01, 69.9, 2.02, 40.2, "OK"),
]

for row in test_data:
    c.execute("""
        INSERT INTO machine_data
        (machine_id, timestamp, cycle_time, temperature, vibration, torque, status)
        VALUES (?,?,?,?,?,?,?)
    """, row)

print("Add anomalous data in M11: Low Torque")

machine = "M12"


test_data = [
    (machine, start + timedelta(minutes=0), 5.40, 76.5, 3.20, 39.5, "OK"),
    (machine, start + timedelta(minutes=1), 5.35, 77.0, 3.10, 40.0, "OK"),
    (machine, start + timedelta(minutes=2), 5.50, 76.8, 3.25, 39.8, "OK"),
    (machine, start + timedelta(minutes=3), 5.45, 77.2, 3.30, 40.2, "OK"),
    (machine, start + timedelta(minutes=4), 5.38, 76.9, 3.18, 39.9, "OK"),
    (machine, start + timedelta(minutes=5), 5.42, 77.1, 3.22, 40.1, "OK"),
    (machine, start + timedelta(minutes=6), 5.47, 76.7, 3.15, 39.7, "OK"),
    (machine, start + timedelta(minutes=7), 5.39, 77.3, 3.28, 40.3, "OK"),
]


for row in test_data:
    c.execute("""
        INSERT INTO machine_data
        (machine_id, timestamp, cycle_time, temperature, vibration, torque, status)
        VALUES (?,?,?,?,?,?,?)
    """, row)

print("Add anomalous data in M12: Temperature, Vibration, Torque")

machine = "M13"


test_data = [
    (machine, start + timedelta(minutes=0), 4.60, 70.0, 2.00, 50.0, "OK"),
    (machine, start + timedelta(minutes=1), 4.75, 70.1, 2.01, 49.9, "OK"),
    (machine, start + timedelta(minutes=2), 4.90, 70.0, 2.00, 50.1, "OK"),
    (machine, start + timedelta(minutes=3), 5.05, 69.9, 1.99, 50.0, "OK"),
    (machine, start + timedelta(minutes=4), 5.20, 70.1, 2.02, 49.8, "OK"),
    (machine, start + timedelta(minutes=5), 5.35, 70.0, 2.00, 50.2, "OK"),
    (machine, start + timedelta(minutes=6), 5.50, 69.8, 2.01, 49.9, "OK"),
    (machine, start + timedelta(minutes=7), 5.65, 70.0, 2.00, 50.0, "OK"),
]

for row in test_data:
    c.execute("""
        INSERT INTO machine_data
        (machine_id, timestamp, cycle_time, temperature, vibration, torque, status)
        VALUES (?,?,?,?,?,?,?)
    """, row)

conn.commit()
conn.close()

print("Add anomalous data in M13: cycle_trend")