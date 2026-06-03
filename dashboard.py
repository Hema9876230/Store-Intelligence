import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.write("Dashboard Started Successfully")
# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Store Intelligence Dashboard",
    page_icon="🛍️",
    layout="wide"
)

API_URL = "https://store-intelligence.onrender.com"
STORE_ID = "STORE_BLR_001"

# -----------------------------------
# LOAD DATA
# -----------------------------------

try:

    metrics = requests.get(
        f"{API_URL}/stores/{STORE_ID}/metrics"
    ).json()

    funnel = requests.get(
        f"{API_URL}/stores/{STORE_ID}/funnel"
    ).json()

    heatmap = requests.get(
        f"{API_URL}/stores/{STORE_ID}/heatmap"
    ).json()

    anomalies = requests.get(
        f"{API_URL}/stores/{STORE_ID}/anomalies"
    ).json()

    events = requests.get(
        f"{API_URL}/events"
    ).json()

except Exception as e:

    st.error(f"API Connection Error: {e}")
    st.stop()

# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.title("🛍️ Store Intelligence")

st.sidebar.success("System Online")

st.sidebar.metric(
    "Visitors",
    metrics.get("total_visitors", 0)
)

st.sidebar.metric(
    "Purchases",
    metrics.get("purchases", 0)
)

st.sidebar.metric(
    "Revenue",
    f"₹{metrics.get('revenue', 0)}"
)

st.sidebar.metric(
    "Conversion",
    f"{metrics.get('conversion_rate', 0)}%"
)

# -----------------------------------
# TITLE
# -----------------------------------

st.title("🛍️ Store Intelligence Dashboard")

st.info(
    f"""
    Store Analytics Platform

    • Total Visitors: {metrics.get('total_visitors',0)}

    • Purchases: {metrics.get('purchases',0)}

    • Revenue: ₹{metrics.get('revenue',0)}

    • Conversion Rate: {metrics.get('conversion_rate',0)}%
    """
)

# -----------------------------------
# KPI CARDS
# -----------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "👥 Visitors",
    metrics.get("total_visitors", 0)
)

col2.metric(
    "🛒 Purchases",
    metrics.get("purchases", 0)
)

col3.metric(
    "💰 Revenue",
    f"₹{metrics.get('revenue',0)}"
)

col4.metric(
    "📈 Conversion Rate",
    f"{metrics.get('conversion_rate',0)}%"
)

st.divider()

# -----------------------------------
# CAMERA ANALYTICS
# -----------------------------------

st.subheader("📹 Camera Analytics")

camera_df = pd.DataFrame(
    list(
        metrics.get(
            "camera_wise_visitors",
            {}
        ).items()
    ),
    columns=[
        "Camera",
        "Visitors"
    ]
)

camera_chart = px.bar(
    camera_df,
    x="Camera",
    y="Visitors",
    title="Visitors by Camera"
)

st.plotly_chart(
    camera_chart,
    use_container_width=True
)

# -----------------------------------
# REVENUE ANALYTICS
# -----------------------------------

st.subheader("💰 Revenue Analytics")

revenue_df = pd.DataFrame(
    {
        "Metric": [
            "Revenue",
            "Purchases"
        ],
        "Value": [
            metrics.get("revenue", 0),
            metrics.get("purchases", 0)
        ]
    }
)

revenue_chart = px.bar(
    revenue_df,
    x="Metric",
    y="Value",
    title="Revenue Summary"
)

st.plotly_chart(
    revenue_chart,
    use_container_width=True
)

# -----------------------------------
# FUNNEL
# -----------------------------------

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

funnel_chart = px.bar(
    funnel_df,
    x="Stage",
    y="Count",
    title="Customer Funnel"
)

st.plotly_chart(
    funnel_chart,
    use_container_width=True
)

# -----------------------------------
# HEATMAP
# -----------------------------------

st.subheader("🔥 Store Heatmap")

heatmap_df = pd.DataFrame(
    heatmap.get(
        "zones",
        []
    )
)

if not heatmap_df.empty:

    heatmap_chart = px.bar(
        heatmap_df,
        x="zone",
        y="visits",
        title="Zone Popularity"
    )

    st.plotly_chart(
        heatmap_chart,
        use_container_width=True
    )

    st.dataframe(
        heatmap_df,
        use_container_width=True
    )

# -----------------------------------
# ANOMALIES
# -----------------------------------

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

    for anomaly in anomaly_list:

        st.warning(
            f"""
            Type: {anomaly.get('type','UNKNOWN')}

            Severity: {anomaly.get('severity','LOW')}

            Message: {anomaly.get('message','')}
            """
        )

# -----------------------------------
# RECENT EVENTS
# -----------------------------------

st.subheader("📄 Recent Events")

events_list = events.get(
    "events",
    []
)

if len(events_list) > 0:

    event_df = pd.DataFrame(
        events_list
    )

    st.dataframe(
        event_df.tail(20),
        use_container_width=True
    )

# -----------------------------------
# FOOTER
# -----------------------------------

st.caption(
    "Purplle Tech Challenge 2026 | Developed by Hema Rani"
)