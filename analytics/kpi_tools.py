import sqlite3
import numpy as np

DB = "data/machines.db"

def calculate_cycle_stats(machine_id):
    """
Calculates cycle statistics for a specific machine.
Returns mean, 10th and 50th percentiles, and standard deviation.
    """

    with sqlite3.connect(DB) as conn:
        c = conn.cursor()
        c.execute(
            "SELECT cycle_time FROM machine_data WHERE machine_id=?",
            (machine_id,)
        )
        rows = [r[0] for r in c.fetchall()]

    if not rows:  # Avoid errors if there is no data.
        return {
            "machine": machine_id,
            "mean_cycle_time": None,
            "p10": None,
            "p50": None,
            "std": None
        }

    arr = np.array(rows, dtype=float)

    return {
        "machine": machine_id,
        "mean_cycle_time": float(arr.mean()),
        "p10": float(np.percentile(arr, 10)),
        "p50": float(np.percentile(arr, 50)),
        "std": float(arr.std())
    }