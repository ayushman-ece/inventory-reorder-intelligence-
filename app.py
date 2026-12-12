import streamlit as st
import pandas as pd

from forecasting import build_forecast
from inventory import build_reorder_plan, validate_sales_data
from data_generator import generate_sample_data


st.set_page_config(
    page_title="Inventory Reorder Intelligence",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Inventory Reorder Intelligence")

st.caption(
    "Demand forecasting, stockout risk, and replenishment planning."
)


# Sidebar
with st.sidebar:

    st.header("Data")

    uploaded = st.file_uploader(
        "Upload sales history CSV",
        type=["csv"]
    )

    horizon = st.slider(
        "Forecast horizon (days)",
        7, 30, 14, 7
    )

    st.caption(
        "Required columns: date, sku, units_sold, "
        "current_stock, lead_time_days, unit_cost"
    )


# Load data
try:

    sales = (
        pd.read_csv(uploaded)
        if uploaded
        else generate_sample_data()
    )

except Exception as exc:

    st.error(f"Could not read CSV: {exc}")
    st.stop()


# Validate
errors = validate_sales_data(sales)

if errors:

    st.error("Please fix the uploaded data:")

    for error in errors:
        st.write(f"- {error}")

    st.stop()


# Forecast and recommendations
forecast = build_forecast(sales, horizon)

plan = build_reorder_plan(sales, forecast)

attention = int(
    plan["status"].isin(
        ["Reorder now", "Stockout risk"]
    ).sum()
)


# KPI cards
a, b, c, d = st.columns(4)

a.metric(
    "Active SKUs",
    plan["sku"].nunique()
)

b.metric(
    "SKUs needing attention",
    attention
)

c.metric(
    "Suggested purchase value",
    f"₹{plan['recommended_order_value'].sum():,.0f}"
)

d.metric(
    "Average daily demand",
    f"{forecast['forecast_daily_demand'].mean():.1f}"
)


# Recommendations
st.subheader("Replenishment Recommendations")

priority = plan.sort_values(
    "priority_score",
    ascending=False
)

cols = [
    "sku",
    "current_stock",
    "forecast_daily_demand",
    "lead_time_days",
    "safety_stock",
    "reorder_point",
    "recommended_order_qty",
    "recommended_order_value",
    "status"
]

st.dataframe(
    priority[cols],
    use_container_width=True,
    hide_index=True
)


# Charts
left, right = st.columns(2)

with left:

    st.subheader("Inventory Status")

    st.bar_chart(
        plan["status"].value_counts()
    )

with right:

    st.subheader("Forecast Demand by SKU")

    st.bar_chart(
        forecast.set_index("sku")["forecast_daily_demand"]
    )


# SKU details
st.subheader("SKU Demand History")

sku = st.selectbox(
    "Choose SKU",
    sorted(sales["sku"].unique())
)

history = sales[sales["sku"] == sku].copy()

history["date"] = pd.to_datetime(history["date"])

st.line_chart(
    history.sort_values("date")
    .set_index("date")["units_sold"]
    .asfreq("D")
    .fillna(0)
)

row = plan[plan["sku"] == sku].iloc[0]

st.write(
    f"**{sku}: {row['status']}** — "
    f"Suggested order: {int(row['recommended_order_qty'])} units."
)


# Export
st.download_button(
    "Download Reorder Plan CSV",
    priority.to_csv(index=False),
    "reorder_plan.csv",
    "text/csv"
)

st.caption(
    "Baseline estimates only. Review supplier constraints "
    "and validate forecasts before purchasing."
)