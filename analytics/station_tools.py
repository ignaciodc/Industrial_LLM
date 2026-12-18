import sqlite3
import numpy as np

from analytics.specs import DB_PATH as DB, Z_THRESHOLD

def analyze_machine(machine_id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
        SELECT cycle_time, temperature, vibration, torque
        FROM machine_data
        WHERE machine_id=?
        ORDER BY timestamp, id
    """, (machine_id,))

    rows = c.fetchall()
    conn.close()

    if not rows:
        return {
            "machine": machine_id,
            "mean_cycle_time": None,
            "std_cycle_time": None,
            "mean_temperature": None,
            "mean_vibration": None,
            "mean_torque": None,
            "cycle_trend": None,
            "anomalies": [],
            "anomaly_detected": False,
            "error": f"No data found for machine {machine_id}"
        }
    


    data = np.array(rows)

    cycle = data[:, 0]
    temp = data[:, 1]
    vib = data[:, 2]
    torque = data[:, 3]

    def stats(arr):
        return float(arr.mean()), float(arr.std())

    mean_cycle, std_cycle = stats(cycle)
    mean_temp, std_temp = stats(temp)
    mean_vib, std_vib = stats(vib)
    mean_torque, std_torque = stats(torque)

    # Cycle-time trend: change of the least-squares line fitted to the whole
    # observation window (slope x (n-1)), in seconds. Unlike "last sample minus
    # mean" it is not dominated by the noise of a single observation.
    if len(cycle) > 1:
        slope = np.polyfit(np.arange(len(cycle)), cycle, 1)[0]
        trend_cycle = float(slope * (len(cycle) - 1))
    else:
        trend_cycle = 0.0

    anomalies = []

    def check_anomaly(arr, name):
        mean, std = stats(arr)
        if std == 0:
            return

        z = (arr[-1] - mean) / std
        if abs(z) > Z_THRESHOLD:
            anomalies.append({
                "parameter": name,
                "z_score": float(z)
            })

    check_anomaly(cycle, "cycle_time")
    check_anomaly(temp, "temperature")
    check_anomaly(vib, "vibration")
    check_anomaly(torque, "torque")

    return {
        "machine": machine_id,
        "found": True,
        "error": None,
        "mean_cycle_time": mean_cycle,
        "std_cycle_time": std_cycle,
        "mean_temperature": mean_temp,
        "mean_vibration": mean_vib,
        "mean_torque": mean_torque,
        "cycle_trend": trend_cycle,
        "anomalies": anomalies,
        "anomaly_detected": len(anomalies) > 0
    }