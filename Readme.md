# 🛍️ Store Intelligence System

## AI-Powered Retail Analytics Platform

Store Intelligence System is an end-to-end retail analytics platform that transforms CCTV footage and sales transactions into actionable business insights.

The platform uses Computer Vision, Event Processing, Data Analytics, and Interactive Dashboards to help retailers understand customer behavior, store performance, operational bottlenecks, and revenue trends.

Developed as a submission for the **Purplle Tech Challenge 2026**.

---

# Problem Statement

Retail businesses require real-time visibility into:

* Customer Footfall
* Visitor-to-Purchase Conversion
* Zone Popularity
* Revenue Performance
* Queue Build-up Detection
* Operational Anomalies

Traditional monitoring approaches are manual, reactive, and difficult to scale across multiple stores and CCTV streams.

---

# Solution Overview

The proposed solution combines:

* Computer Vision
* Multi-Object Tracking
* Event Processing
* Retail Analytics
* Dashboard Visualization

The system automatically detects customers from CCTV footage, tracks movement across cameras, generates visitor events, integrates sales transactions, and exposes analytics through APIs and dashboards.

---

# Key Features

## Multi-Camera Visitor Tracking

* Processes 5 CCTV video streams
* Customer detection using YOLOv8
* Customer tracking using ByteTrack
* Unique Visitor ID generation
* Entry Event creation
* Camera-wise visitor analytics

---

## Sales Intelligence

* Processes retail transaction data
* Generates purchase events
* Revenue analytics
* Average basket size calculation
* Visitor-to-purchase conversion tracking

---

## Analytics APIs

### Metrics API

Provides:

* Total Visitors
* Camera-wise Visitors
* Purchases
* Revenue
* Average Basket Size
* Conversion Rate

---

### Funnel Analytics API

Tracks customer journey:

* Entry
* Zone Visit
* Billing Queue
* Purchase
* Drop-off Analysis

---

### Heatmap Analytics API

Zone popularity analysis:

* Entrance
* Skincare
* Makeup
* Billing

---

### Anomaly Detection API

Detects:

* High Traffic
* Low Traffic
* Queue Build-up
* Operational Alerts

---

# System Architecture

```text
5 CCTV Cameras
        │
        ▼
YOLOv8 Detection
        │
        ▼
ByteTrack Tracking
        │
        ▼
Visitor Event Generation
        │
        ▼
SQLite + JSONL Storage
        │
        ▼
Sales Transaction Integration
        │
        ▼
Analytics Engine
        │
        ▼
FastAPI Backend
        │
        ▼
Streamlit Dashboard
```

Architecture Diagram:

```text
docs/architecture.png
```

---

# Results

## CCTV Analytics

* Cameras Processed: 5
* Total Visitors Detected: 158
* Multi-Camera Tracking Enabled

### Camera-wise Visitors

| Camera | Visitors |
| ------ | -------- |
| CAM 1  | 32       |
| CAM 2  | 65       |
| CAM 3  | 36       |
| CAM 4  | 0        |
| CAM 5  | 25       |

---

## Sales Analytics

* Purchases Processed: 101
* Revenue Generated: ₹34,331.71
* Average Basket Size: ₹339.92

---

## Business Metrics

* Conversion Rate: 63.92%
* Funnel Analytics Available
* Heatmap Analytics Available
* Anomaly Detection Available

---

# Dashboard

The project includes a Streamlit-based dashboard for interactive retail analytics.

## Dashboard Features

* KPI Cards
* Camera-wise Analytics
* Revenue Analytics
* Funnel Analytics
* Heatmap Visualization
* Anomaly Detection
* Recent Events Monitoring

Launch Dashboard:

```bash
streamlit run dashboard.py
```

Default URL:

```text
http://localhost:8501
```

---

# Technology Stack

## Computer Vision

* YOLOv8
* OpenCV
* Supervision
* ByteTrack

## Backend

* FastAPI
* Pydantic

## Database

* SQLite

## Data Processing

* Pandas
* JSONL

## Visualization

* Streamlit
* Plotly

## Containerization

* Docker
* Docker Compose

## Language

* Python 3.13

---

# Project Structure

```text
store-intelligence/

├── app/
│   ├── main.py
│   ├── metrics.py
│   ├── funnel.py
│   ├── heatmap.py
│   ├── anomalies.py
│   ├── ingestion.py
│   ├── models.py
│
├── pipeline/
│   ├── tracker.py
│   ├── detect.py
│   ├── purchase_events.py
│   ├── read_sales.py
│
├── docs/
│   ├── architecture.png
│   └── screenshots/
│
├── tests/
│
├── CCTV Footage/
│
├── dashboard.py
├── store.db
├── events.jsonl
├── purchase_events.jsonl
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# API Endpoints

## Health Check

```http
GET /health
```

---

## Event Ingestion

```http
POST /events/ingest
```

---

## Event Retrieval

```http
GET /events
```

---

## Store Metrics

```http
GET /stores/{store_id}/metrics
```

---

## Funnel Analytics

```http
GET /stores/{store_id}/funnel
```

---

## Heatmap Analytics

```http
GET /stores/{store_id}/heatmap
```

---

## Anomaly Detection

```http
GET /stores/{store_id}/anomalies
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
cd store-intelligence
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Project

## Generate Visitor Events

```bash
python pipeline/tracker.py
```

---

## Generate Purchase Events

```bash
python pipeline/purchase_events.py
```

---

## Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Launch Dashboard

```bash
streamlit run dashboard.py
```

Dashboard URL:

```text
http://localhost:8501
```

---

# Docker Deployment

## Build Docker Image

```bash
docker build -t store-intelligence .
```

---

## Run Docker Container

```bash
docker run -p 8000:8000 store-intelligence
```

---

## Docker Compose

```bash
docker compose up --build
```

---

# Testing

Run all tests:

```bash
pytest tests/
```

---

# Future Improvements

* Real-Time Video Stream Processing
* Zone-Level Visitor Tracking
* Staff Activity Monitoring
* Multi-Store Support
* Predictive Retail Analytics
* Cloud Deployment
* Real-Time Alerts
* AI-Powered Recommendations

---

# Screenshots

Add screenshots inside:

```text
docs/screenshots/
```

Recommended:

* dashboard_home.png
* camera_analytics.png
* funnel.png
* heatmap.png
* anomalies.png
* swagger.png
* sqlite.png
* docker_build.png

---

# Author

**Hema Rani**

B.Tech AIML

Purplle Tech Challenge 2026 Submission
