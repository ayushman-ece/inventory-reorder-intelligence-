import pandas as pd


def build_forecast(sales, horizon_days=14):

    data = sales.copy()
    data["date"] = pd.to_datetime(data["date"])

    latest = data["date"].max()

    results = []

    for sku, group in data.groupby("sku"):

        group = group.sort_values("date")

        recent = group[
            group["date"] > latest - pd.Timedelta(days=28)
        ]["units_sold"].astype(float)

        last7 = group[
            group["date"] > latest - pd.Timedelta(days=7)
        ]["units_sold"].astype(float)

        prev21 = group[
            (group["date"] <= latest - pd.Timedelta(days=7)) &
            (group["date"] > latest - pd.Timedelta(days=28))
        ]["units_sold"].astype(float)

        if len(last7):
            daily = (
                0.6 * last7.mean() +
                0.4 * (
                    prev21.mean()
                    if len(prev21)
                    else last7.mean()
                )
            )
        else:
            daily = recent.mean()

        std = (
            float(recent.std(ddof=1))
            if len(recent) > 1
            else 0.0
        )

        results.append({
            "sku": sku,
            "forecast_daily_demand": max(0.0, float(daily)),
            "daily_demand_std": max(0.0, std),
            "forecast_horizon_demand": max(0.0, float(daily)) * horizon_days
        })

    return pd.DataFrame(results)