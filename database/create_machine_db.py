"""
Create the synthetic machine database (data/machines.db).

* M1-M3: 500 one-minute records each, drawn from normal distributions with a
  fixed seed (default 42) so the database is exactly reproducible.
* M9-M13: short injected abnormal scenarios (see abnormal_datas.py).

Usage:  python database/create_machine_db.py [--seed 42]
"""
import argparse
import random
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from analytics.specs import DB_PATH  # noqa: E402
from database.abnormal_datas import insert_scenarios  # noqa: E402

MACHINES = ["M1", "M2", "M3"]
N_RECORDS = 500
START = datetime(2026, 1, 1)


def main(seed: int = 42):
    rng = random.Random(seed)
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Always rebuild from scratch. The table is dropped instead of deleting the file,
    # which fails on Windows when another process still has the database open.
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DROP TABLE IF EXISTS machine_data")
    c.execute("""
        CREATE TABLE machine_data (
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

    for i in range(N_RECORDS):
        ts = (START + timedelta(minutes=i)).isoformat(sep=" ")
        for machine in MACHINES:
            c.execute(
                "INSERT INTO machine_data (machine_id, timestamp, cycle_time, temperature, "
                "vibration, torque, status) VALUES (?,?,?,?,?,?,?)",
                (
                    machine,
                    ts,
                    rng.normalvariate(5.0, 0.1),   # cycle time [s]
                    rng.normalvariate(70, 2),      # temperature [degC]
                    rng.normalvariate(2, 0.4),     # vibration
                    rng.normalvariate(50, 5),      # torque
                    "OK",
                ),
            )
    conn.commit()
    insert_scenarios(conn)
    n = c.execute("SELECT COUNT(*) FROM machine_data").fetchone()[0]
    conn.close()
    print(f"Created {DB_PATH} with {n} records (seed={seed}).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=42)
    main(parser.parse_args().seed)
