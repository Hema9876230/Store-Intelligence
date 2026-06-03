import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Store Intelligence Dashboard",
    page_icon="🛍️",
    layout="wide"
)

API_URL = "https://store-intelligence.onrender.com"
STORE_ID = "STORE_BLR_001"

try:

    metrics = requests.get(
        f"{API_URL}/stores/{STORE_ID}/metrics",
        timeout=30
    ).json()

    funnel = requests.get(
        f"{API_URL}/stores/{STORE_ID}/funnel",
        timeout=30
    ).json()

    heatmap = requests.get(
        f"{API_URL}/stores/{STORE_ID}/heatmap",
        timeout=30
    ).json()

    anomalies = requests.get(
        f"{API_URL}/stores/{STORE_ID}/anomalies",
        timeout=30
    ).json()

except Exception as e:

    st.error(f"API Error: {e}")
    st.stop()

st.title("🛍️ Store Intelligence Dashboard")

# KPI Cards

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Visitors",
    metrics.get("total_visitors", 0)
)

col2.metric(
    "Purchases",
    metrics.get("purchases", 0)
)

col3.metric(
    "Revenue",
    f"₹{metrics.get('revenue', 0)}"
)

col4.metric(
    "Conversion Rate",
    f"{metrics.get('conversion_rate', 0)}%"
)

st.divider()

# Camera Analytics

st.subheader("📹 Camera Analytics")

camera_data = metrics.get(
    "camera_wise_visitors",
    {}
)

if len(camera_data) > 0:

    camera_df = pd.DataFrame(
        list(camera_data.items()),
        columns=["Camera", "Visitors"]
    )

    fig = px.bar(
        camera_df,
        x="Camera",
        y="Visitors",
        title="Visitors by Camera"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# Funnel

st.subheader("🛒 Customer Funnel")

funnel_df = pd.DataFrame(
    {
        "Stage": [
            "Entry",
            "Zone Visit",
            "Billing Queue",
            "Purchase"
        ],
        "Count": [
            funnel.get("entry", 0),
            funnel.get("zone_visit", 0),
            funnel.get("billing_queue", 0),
            funnel.get("purchase", 0)
        ]
    }
)

fig = px.bar(
    funnel_df,
    x="Stage",
    y="Count",
    title="Customer Funnel"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Heatmap

st.subheader("🔥 Store Heatmap")

heatmap_df = pd.DataFrame(
    heatmap.get("zones", [])
)

if not heatmap_df.empty:

    fig = px.bar(
        heatmap_df,
        x="zone",
        y="visits",
        title="Zone Popularity"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# Anomalies

st.subheader("⚠️ Anomalies")

anomaly_list = anomalies.get(
    "anomalies",
    []
)

if len(anomaly_list) == 0:

    st.success(
        "No anomalies detected"
    )

else:

    st.json(anomaly_list)

st.caption(
    "Purplle Tech Challenge 2026 | Hema Rani"
)