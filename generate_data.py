"""
generate_data.py
Generates synthetic operations data and saves to CSV files in /data/.
Run this once before starting the dashboard: python generate_data.py
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os
import random

random.seed(42)
np.random.seed(42)

os.makedirs("data", exist_ok=True)

# ── 1. Fleet / Machinery usage ─────────────────────────────────────────────
machines = [
    ("EX-001", "Excavator"), ("EX-002", "Excavator"), ("EX-003", "Excavator"),
    ("LD-001", "Loader"),    ("LD-002", "Loader"),
    ("TR-001", "Truck"),     ("TR-002", "Truck"),     ("TR-003", "Truck"),
    ("GR-001", "Grader"),    ("CR-001", "Crane"),
]

days = pd.date_range(end=datetime.today(), periods=90, freq="D")
fleet_rows = []
for day in days:
    for machine_id, machine_type in machines:
        base_util = {"Excavator": 85, "Loader": 72, "Truck": 90,
                     "Grader": 60, "Crane": 53}[machine_type]
        utilisation = round(
            min(100, max(0, base_util + np.random.normal(0, 6))), 1
        )
        hours_used = round(utilisation / 100 * 8, 1)
        fuel_consumption = round(hours_used * random.uniform(12, 20), 1)
        idle_time = round((8 - hours_used) * random.uniform(0.3, 0.8), 1)
        fleet_rows.append({
            "date": day.date(),
            "machine_id": machine_id,
            "machine_type": machine_type,
            "utilisation_pct": utilisation,
            "hours_used": hours_used,
            "fuel_litres": fuel_consumption,
            "idle_hours": idle_time,
            "maintenance_flag": 1 if random.random() < 0.05 else 0,
        })

fleet_df = pd.DataFrame(fleet_rows)

# ── Introduce dirty data (for the cleaning demo) ───────────────────────────
dirty_idx = fleet_df.sample(frac=0.03).index
fleet_df.loc[dirty_idx, "utilisation_pct"] = np.nan  # nulls
fleet_df.loc[fleet_df.sample(frac=0.02).index, "fuel_litres"] = -999  # negatives
fleet_df.to_csv("data/fleet_raw.csv", index=False)
print(f"[fleet_raw.csv]     {len(fleet_df)} rows, {fleet_df.isnull().sum().sum()} nulls, "
      f"{(fleet_df == -999).sum().sum()} corrupt values")

# ── 2. Purchase Orders ────────────────────────────────────────────────────
suppliers = ["Simba Parts", "NairobiTech", "KE Supplies",
             "ProFleet Ltd", "Afrique Co.", "SteelWorks EA", "TechMart KE"]
statuses  = ["On track", "Pending", "Delayed", "Delivered"]

po_rows = []
for i in range(1, 61):
    order_date = datetime.today() - timedelta(days=random.randint(5, 60))
    lead_days  = random.randint(7, 30)
    eta        = order_date + timedelta(days=lead_days)
    delay_days = 0
    if random.random() < 0.25:
        delay_days = random.randint(1, 8)
        eta += timedelta(days=delay_days)
    status = (
        "Delivered" if eta.date() < datetime.today().date() and random.random() > 0.2
        else ("Delayed" if delay_days > 0 else random.choice(["On track", "Pending"]))
    )
    po_rows.append({
        "po_number": f"PO-{1040 + i}",
        "supplier": random.choice(suppliers),
        "order_date": order_date.date(),
        "eta": eta.date(),
        "quantity": random.randint(5, 200),
        "unit_price_usd": round(random.uniform(50, 2000), 2),
        "status": status,
        "delay_days": delay_days,
    })

po_df = pd.DataFrame(po_rows)
po_df["total_value_usd"] = (po_df["quantity"] * po_df["unit_price_usd"]).round(2)
po_df.to_csv("data/purchase_orders.csv", index=False)
print(f"[purchase_orders.csv] {len(po_df)} rows, status breakdown:\n"
      f"  {po_df['status'].value_counts().to_dict()}")

# ── 3. Deliveries ─────────────────────────────────────────────────────────
delivery_rows = []
for day in days:
    planned   = random.randint(8, 18)
    on_time   = int(planned * random.uniform(0.82, 0.97))
    delayed   = planned - on_time
    delivery_rows.append({
        "date": day.date(),
        "planned_deliveries": planned,
        "on_time": on_time,
        "delayed": delayed,
        "on_time_pct": round(on_time / planned * 100, 1),
    })

del_df = pd.DataFrame(delivery_rows)
del_df.to_csv("data/deliveries.csv", index=False)
print(f"[deliveries.csv]    {len(del_df)} rows")
print("\nAll data files written to /data/. Run: python clean_data.py next.")
