import numpy as np
import pandas as pd


def generate_sample_data(seed=42, days=180, sku_count=12):

    rng = np.random.default_rng(seed)

    dates = pd.date_range(
        end=pd.Timestamp.today().normalize(),
        periods=days,
        freq="D"
    )

    rows = []

    for i in range(1, sku_count + 1):

        sku = f"SKU-{i:03d}"

        base = float(rng.uniform(2, 18))
        lead = int(rng.integers(3, 15))
        stock = int(rng.integers(20, 180))
        cost = round(float(rng.uniform(120, 2500)), 2)

        for idx, day in enumerate(dates):

            weekend = 1.15 if day.dayofweek in (4, 5) else 0.95

            demand = max(
                0,
                int(round(
                    rng.normal(
                        base * weekend * (1 + 0.0008 * idx),
                        max(1, base * 0.25)
                    )
                ))
            )

            rows.append({
                "date": day.date().isoformat(),
                "sku": sku,
                "units_sold": demand,
                "current_stock": stock,
                "lead_time_days": lead,
                "unit_cost": cost
            })

    return pd.DataFrame(rows)