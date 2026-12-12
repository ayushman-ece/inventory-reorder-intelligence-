import numpy as np
import pandas as pd

REQUIRED = [
    "date",
    "sku",
    "units_sold",
    "current_stock",
    "lead_time_days",
    "unit_cost"
]


def validate_sales_data(df):

    missing = [c for c in REQUIRED if c not in df.columns]

    if missing:
        return [f"Missing required columns: {', '.join(missing)}"]

    if df.empty:
        return ["CSV contains no data rows."]

    errors = []

    if df["sku"].isna().any() or (
        df["sku"].astype(str).str.strip() == ""
    ).any():
        errors.append("SKU values cannot be blank.")

    for col in [
        "units_sold",
        "current_stock",
        "lead_time_days",
        "unit_cost"
    ]:

        values = pd.to_numeric(df[col], errors="coerce")

        if values.isna().any():
            errors.append(f"{col} must contain numeric values.")

        elif (values < 0).any():
            errors.append(f"{col} cannot contain negative values.")

    if pd.to_datetime(df["date"], errors="coerce").isna().any():
        errors.append("date must contain valid dates.")

    if not errors and df["sku"].nunique() > 500:
        errors.append("Maximum supported SKU count is 500.")

    return errors


def build_reorder_plan(sales, forecast):

    data = sales.copy()
    data["date"] = pd.to_datetime(data["date"])

    latest = (
        data.sort_values("date")
        .groupby("sku", as_index=False)
        .tail(1)
    )

    plan = latest[
        ["sku", "current_stock", "lead_time_days", "unit_cost"]
    ].merge(forecast, on="sku")

    # Safety stock calculation
    plan["safety_stock"] = np.ceil(
        1.65 *
        plan["daily_demand_std"] *
        np.sqrt(plan["lead_time_days"])
    )

    # Reorder point
    plan["reorder_point"] = np.ceil(
        plan["forecast_daily_demand"] *
        plan["lead_time_days"] +
        plan["safety_stock"]
    )

    # Recommended purchase quantity
    plan["recommended_order_qty"] = np.maximum(
        0,
        np.ceil(
            plan["forecast_daily_demand"] * 30 +
            plan["safety_stock"] -
            plan["current_stock"]
        )
    ).astype(int)

    # Purchase value
    plan["recommended_order_value"] = (
        plan["recommended_order_qty"] *
        plan["unit_cost"]
    )

    # Inventory status
    plan["status"] = np.select(
        [
            plan["current_stock"] <=
            plan["forecast_daily_demand"] *
            plan["lead_time_days"],

            plan["current_stock"] <= plan["reorder_point"]
        ],
        [
            "Stockout risk",
            "Reorder now"
        ],
        default="Healthy"
    )

    plan["priority_score"] = (
        plan["forecast_daily_demand"] *
        plan["lead_time_days"] -
        plan["current_stock"]
    ).clip(lower=0)

    return plan