# Operations Analytics Dashboard
### Junior Data Analyst & Operations Assistant — Portfolio Project

A full-stack data analytics project demonstrating every competency listed in the job description:
data collection & extraction, cleaning & transformation, trend analysis, dashboard design, fleet analytics, and purchase order tracking.

---

## Tech stack

| Layer       | Technology                          |
|-------------|-------------------------------------|
| Data        | Python · Pandas · NumPy             |
| Backend     | Flask (REST API)                    |
| Frontend    | HTML · CSS · JavaScript · Chart.js  |
| Data format | CSV · JSON                          |

---

## Project structure

```
ops_dashboard/
│
├── generate_data.py        # Step 1 — synthetic data generation (raw, dirty)
├── clean_data.py           # Step 2 — cleaning, imputation, feature engineering
├── app.py                  # Step 3 — Flask API server
│
├── templates/
│   └── index.html          # Interactive dashboard (Chart.js)
│
├── data/                   # Auto-created when you run scripts
│   ├── fleet_raw.csv
│   ├── fleet_clean.csv
│   ├── purchase_orders.csv
│   ├── purchase_orders_clean.csv
│   ├── deliveries.csv
│   └── summary.json
│
└── requirements.txt
```

---

## Setup (5 minutes)

### 1 — Clone / download the project folder

### 2 — Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate          # Mac / Linux
venv\Scripts\activate             # Windows
```

### 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### 4 — Generate synthetic data
```bash
python generate_data.py
```
Output:
```
[fleet_raw.csv]       900 rows, 27 nulls, 18 corrupt values
[purchase_orders.csv] 60 rows
[deliveries.csv]      90 rows
```

### 5 — Run the data cleaning pipeline
```bash
python clean_data.py
```
Output:
```
[FLEET] Raw shape: (900, 9)
  Nulls found    : 27
  Corrupt values : 18
  Remaining nulls: 0
  Data quality   : 97.2%
...
✓ All cleaning complete.
```

### 6 — Start the dashboard
```bash
python app.py
```
Open your browser at **http://127.0.0.1:5000**

---

## What each file demonstrates

### `generate_data.py` — Data Collection & Extraction
- Simulates querying a data warehouse (90 days × 10 machines = 900 fleet records)
- Generates purchase orders and delivery data with realistic distributions
- **Intentionally injects dirty data**: nulls (3%), corrupt -999 values (2%) to demonstrate cleaning need

### `clean_data.py` — Data Cleaning & Transformation
- Detects and reports data quality issues
- Replaces corrupt sentinel values with NaN
- Imputes nulls using **group median** (machine type + weekday) — a realistic, context-aware strategy
- Clips out-of-range values
- Engineers new features: `efficiency_score`, `week`, `days_to_eta`, `status_code`
- Produces a final quality score (97.2%)

### `app.py` — Backend API / Statistical Analysis
- `/api/summary`   — KPI aggregations with period-over-period delta
- `/api/fleet`     — Utilisation by machine type + weekly trend (dynamic period filtering)
- `/api/deliveries`— Daily on-time vs delayed counts
- `/api/purchase_orders` — Active PO table + status distribution

### `templates/index.html` — Dashboard & Visualisation
- 4 KPI cards with trend arrows
- Horizontal bar chart — utilisation by machinery type
- Line chart — weekly utilisation trend
- Bar chart — fuel consumption per week
- Stacked bar chart — daily delivery performance (on-time vs delayed)
- Doughnut chart — PO status distribution
- Data table — active purchase orders with delay flags
- Pipeline log — shows the data cleaning steps as a live activity feed
- **Period selector** — all charts update dynamically (30 / 60 / 90 days)

---

## Portfolio talking points

When presenting this project, highlight:

1. **End-to-end ownership** — from raw dirty data to a live interactive dashboard
2. **Data quality** — quantified the problem (27 nulls, 18 corrupt values), applied a principled fix, and reported the outcome (97.2% quality score)
3. **Domain relevance** — fleet utilisation, machinery efficiency scores, and PO delay detection map directly to operations analytics roles
4. **Clean separation of concerns** — data pipeline (Python) vs API (Flask) vs visualisation (JS) shows software engineering awareness
5. **Actionable output** — the dashboard surfaces delayed POs and underutilised machinery — not just charts, but decisions

---

## Extending the project (bonus ideas)

- Add a `analysis.py` with correlation analysis (fuel vs utilisation) using `scipy.stats`
- Export the dashboard as a PDF report with `pdfkit` or `weasyprint`
- Replace synthetic data with a real public dataset (e.g. Kaggle fleet or logistics dataset)
- Deploy to a free host: [Render](https://render.com) or [Railway](https://railway.app)
- Add user authentication with Flask-Login for a "production" feel
