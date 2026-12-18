"""
Injected abnormal scenarios (M9-M13) for the synthetic machine database.

Each scenario is a short, fully specified series (no randomness), stored with
a fixed start timestamp so that the database is reproducible.
This module is imported by create_machine_db.py; it can also be run directly
to (re)insert the scenarios into an existing database.
"""
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

SCENARIO_START = datetime(2026, 2, 1)

# machine -> (description, [(minute, cycle_time, temperature, vibration, torque), ...])
SCENARIOS = {
    "M9": (
        "high temperature",
        [
            (0, 5.02, 76.8, 2.02, 49.8),
            (1, 5.01, 77.1, 1.98, 50.2),
            (2, 4.99, 76.5, 2.01, 50.0),
            (3, 5.03, 77.4, 2.0, 49.9),
            (4, 5.0, 76.9, 2.03, 50.1),
            (5, 5.04, 77.2, 1.99, 49.7),
            (6, 5.01, 76.7, 2.04, 50.3),
            (7, 4.98, 77.0, 2.02, 49.8),
            (8, 5.02, 76.6, 2.01, 50.0),
            (9, 5.0, 77.3, 1.97, 49.9),
            (10, 5.03, 76.8, 2.0, 50.4),
            (11, 5.01, 77.1, 2.02, 49.6),
        ],
    ),
    "M10": (
        "high vibration",
        [
            (0, 5.0, 70.1, 3.1, 50.0),
            (1, 5.01, 69.9, 3.2, 49.8),
            (2, 4.99, 70.0, 3.05, 50.2),
            (3, 5.02, 70.2, 3.15, 49.9),
            (4, 5.0, 69.8, 3.08, 50.1),
            (5, 5.01, 70.1, 3.18, 49.7),
            (6, 5.03, 70.0, 3.12, 50.0),
            (7, 4.98, 69.9, 3.09, 50.3),
        ],
    ),
    "M11": (
        "low torque",
        [
            (0, 5.0, 70.0, 2.0, 39.8),
            (1, 5.02, 69.9, 2.02, 40.1),
            (2, 4.99, 70.1, 1.98, 39.5),
            (3, 5.01, 70.2, 2.01, 40.3),
            (4, 5.0, 69.8, 2.0, 39.9),
            (5, 5.03, 70.0, 2.03, 40.0),
            (6, 4.98, 70.1, 1.99, 39.7),
            (7, 5.01, 69.9, 2.02, 40.2),
        ],
    ),
    "M12": (
        "high temperature, vibration and cycle time with low torque",
        [
            (0, 5.4, 76.5, 3.2, 39.5),
            (1, 5.35, 77.0, 3.1, 40.0),
            (2, 5.5, 76.8, 3.25, 39.8),
            (3, 5.45, 77.2, 3.3, 40.2),
            (4, 5.38, 76.9, 3.18, 39.9),
            (5, 5.42, 77.1, 3.22, 40.1),
            (6, 5.47, 76.7, 3.15, 39.7),
            (7, 5.39, 77.3, 3.28, 40.3),
        ],
    ),
    "M13": (
        "increasing cycle time",
        [
            (0, 4.6, 70.0, 2.0, 50.0),
            (1, 4.75, 70.1, 2.01, 49.9),
            (2, 4.9, 70.0, 2.0, 50.1),
            (3, 5.05, 69.9, 1.99, 50.0),
            (4, 5.2, 70.1, 2.02, 49.8),
            (5, 5.35, 70.0, 2.0, 50.2),
            (6, 5.5, 69.8, 2.01, 49.9),
            (7, 5.65, 70.0, 2.0, 50.0),
        ],
    ),
}


def insert_scenarios(conn):
    """Insert M9-M13 (replacing any previous rows of these machines)."""
    c = conn.cursor()
    for machine, (_, rows) in SCENARIOS.items():
        c.execute("DELETE FROM machine_data WHERE machine_id=?", (machine,))
        for minute, cycle, temp, vib, torque in rows:
            ts = (SCENARIO_START + timedelta(minutes=minute)).isoformat(sep=" ")
            c.execute(
                "INSERT INTO machine_data (machine_id, timestamp, cycle_time, temperature, "
                "vibration, torque, status) VALUES (?,?,?,?,?,?,?)",
                (machine, ts, cycle, temp, vib, torque, "OK"),
            )
    conn.commit()


if __name__ == "__main__":
    from analytics.specs import DB_PATH

    with sqlite3.connect(DB_PATH) as connection:
        insert_scenarios(connection)
    print(f"Scenarios {', '.join(SCENARIOS)} inserted into {DB_PATH}")
