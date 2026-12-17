import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 20000
prices = {"Laptop": 55000, "Phone": 20000, "Printer": 15000, "Router": 4500, "Headset": 2500}
dates = pd.date_range("2025-01-01", "2025-12-31")
weights = np.where(dates.month >= 10, 1.6, 1.0)
df = pd.DataFrame({
    "order_date": rng.choice(dates, n, p=weights / weights.sum()),
    "region": rng.choice(["Nairobi", "Mombasa", "Kisumu", "Nakuru"], n, p=[.45, .25, .18, .12]),
    "product": rng.choice(list(prices), n, p=[.1, .3, .1, .2, .3]),
    "quantity": rng.integers(1, 6, n),
})
df["revenue"] = df.quantity * df["product"].map(prices)
df["order_date"] = df.order_date.dt.strftime("%Y-%m-%d")

Path("output").mkdir(exist_ok=True)
db = sqlite3.connect("sales.db")
df.to_sql("sales", db, if_exists="replace", index=False)

for query in sorted(Path("sql").glob("*.sql")):
    result = pd.read_sql(query.read_text(), db)
    result.to_csv(f"output/{query.stem}.csv", index=False)
    print(f"\n== {query.stem} ==\n{result.to_string(index=False)}")
    result.plot.bar(x=result.columns[0], y="revenue", legend=False, title=query.stem)
    plt.ylabel("Revenue (KES)")
    plt.tight_layout()
    plt.savefig(f"output/{query.stem}.png")
    plt.close()
db.close()
