from fastapi import FastAPI
from datetime import datetime
from app.ingestion import router

app = FastAPI(
    title="Store Intelligence API",
    description="Purplle Tech Challenge 2026",
    version="1.0.0"
)

# Register Router
app.include_router(router)
from app.metrics import router as metrics_router
app.include_router(metrics_router)

# Root Endpoint
@app.get("/")
def root():
    return {
        "message": "Store Intelligence API Running"
    }

# Health Endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }

# Metrics Endpoint
from app.metrics import router as metrics_router
app.include_router(metrics_router)
@app.get("/stores/{store_id}/metrics")
def get_metrics(store_id: str):
    return {
        "store_id": store_id,
        "unique_visitors": 0,
        "conversion_rate": 0.0,
        "avg_dwell_time": 0,
        "queue_depth": 0,
        "abandonment_rate": 0
    }

# Funnel Endpoint
@app.get("/stores/{store_id}/funnel")
def get_funnel(store_id: str):
    return {
        "store_id": store_id,
        "entry": 0,
        "zone_visit": 0,
        "billing_queue": 0,
        "purchase": 0
    }

# Heatmap Endpoint
from app.heatmap import router as heatmap_router
app.include_router(heatmap_router)
@app.get("/stores/{store_id}/heatmap")
def get_heatmap(store_id: str):
    return {
        "store_id": store_id,
        "zones": []
    }

# Anomalies Endpoint
from app.anomalies import router as anomalies_router
app.include_router(anomalies_router)
@app.get("/stores/{store_id}/anomalies")
def get_anomalies(store_id: str):
    return {
        "store_id": store_id,
        "anomalies": []
    }