"""
app.py
Flask backend — serves JSON data to the HTML dashboard.
Run: python app.py   →   visit http://127.0.0.1:5000
"""

from flask import Flask, jsonify, render_template, request
import pandas as pd
import json, os

app = Flask(__name__)

# ── Helpers ───────────────────────────────────────────────────────────────
def load(name):
    path = os.path.join("data", name)
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"{path} not found. Run: python generate_data.py && python clean_data.py"
        )
    if name.endswith(".json"):
        with open(path) as f:
            return json.load(f)
    return pd.read_csv(path, parse_dates=["date"] if "fleet" in name or "deliveries" in name else None)


# ── Routes ────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/summary")
def summary():
    return jsonify(load("summary.json"))


@app.route("/api/fleet")
def fleet():
    days = int(request.args.get("days", 30))
    df   = load("fleet_clean.csv")
    df   = df[df["date"] >= df["date"].max() - pd.Timedelta(days=days - 1)]

    by_type = (
        df.groupby("machine_type")["utilisation_pct"]
          .mean()
          .round(1)
          .reset_index()
          .rename(columns={"machine_type": "type", "utilisation_pct": "utilisation"})
    )

    weekly = (
        df.groupby("week")
          .agg(avg_util=("utilisation_pct","mean"),
               total_fuel=("fuel_litres","sum"),
               avg_efficiency=("efficiency_score","mean"))
          .round(1)
          .reset_index()
          .tail(8)
    )

    return jsonify({
        "by_type":  by_type.to_dict("records"),
        "weekly":   weekly.to_dict("records"),
    })


@app.route("/api/deliveries")
def deliveries():
    days = int(request.args.get("days", 30))
    df   = load("deliveries.csv")
    df   = df.tail(days).copy()
    df["date"] = df["date"].astype(str)
    return jsonify(df[["date","on_time","delayed","on_time_pct"]].to_dict("records"))


@app.route("/api/purchase_orders")
def purchase_orders():
    df = load("purchase_orders_clean.csv")
    active = df[df["status"] != "Delivered"].sort_values("days_to_eta").head(10)
    active = active.fillna("")
    active["order_date"] = active["order_date"].astype(str)
    active["eta"]        = active["eta"].astype(str)

    status_counts = df["status"].value_counts().to_dict()

    return jsonify({
        "table":          active[["po_number","supplier","eta","status","delay_days","total_value_usd"]].to_dict("records"),
        "status_counts":  status_counts,
        "total_value":    round(df["total_value_usd"].sum(), 2),
    })


if __name__ == "__main__":
    app.run(debug=True)
