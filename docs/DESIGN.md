# System Design

## Overview

The Store Intelligence System is an AI-powered retail analytics platform that processes CCTV footage and sales transactions to generate actionable business insights.

The system combines Computer Vision, Multi-Object Tracking, Event Processing, Analytics APIs, and Interactive Dashboards to help retailers understand customer behavior and store performance.

---

# High-Level Architecture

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

---

# System Components

## 1. Detection Layer

### Technology

* YOLOv8
* OpenCV

### Responsibility

Detect customers from CCTV footage.

### Input

* CCTV video frames

### Output

* Bounding Boxes
* Confidence Scores
* Person Class Labels

Example:

```text
Person Detected
Confidence: 0.92
Bounding Box: (x1, y1, x2, y2)
```

---

## 2. Tracking Layer

### Technology

* ByteTrack

### Responsibility

Assign persistent IDs to detected customers across frames.

### Input

YOLO detections

### Output

Tracked visitors

Example:

```text
Visitor A → VIS_1

Visitor B → VIS_2

Visitor C → VIS_3
```

This prevents double-counting and enables visitor analytics.

---

## 3. Event Generation Layer

### Responsibility

Convert tracked visitor activity into business events.

### Event Types

#### ENTRY

Generated when a new visitor appears.

Example:

```json
{
  "visitor_id": "VIS_1",
  "event_type": "ENTRY"
}
```

---

#### PURCHASE

Generated from sales transaction data.

Example:

```json
{
  "visitor_id": "VIS_1",
  "event_type": "PURCHASE",
  "amount": 499
}
```

---

## 4. Storage Layer

### SQLite Database

Persistent storage for:

* Visitor Events
* Purchase Events

Database:

```text
store.db
```

---

### JSONL Event Streams

Files:

```text
events.jsonl
purchase_events.jsonl
```

Purpose:

* Lightweight event storage
* Debugging
* Event replay
* Analytics processing

---

## 5. Analytics Engine

The analytics layer processes visitor and purchase events to generate business metrics.

### Metrics Generated

* Total Visitors
* Purchases
* Revenue
* Average Basket Size
* Conversion Rate

---

### Funnel Analytics

Customer journey:

```text
Entry
   ↓
Zone Visit
   ↓
Billing Queue
   ↓
Purchase
```

Used to identify customer drop-offs.

---

### Heatmap Analytics

Measures popularity of store zones:

* Entrance
* Skincare
* Makeup
* Billing

Provides insights into customer movement patterns.

---

### Anomaly Detection

Detects:

* High Traffic
* Low Traffic
* Queue Build-up
* Camera Inactivity

Helps store operators identify operational issues.

---

## 6. API Layer

### Technology

* FastAPI
* Pydantic

### Responsibilities

Expose analytics through REST APIs.

Endpoints:

```http
GET /health

GET /events

POST /events/ingest

GET /stores/{store_id}/metrics

GET /stores/{store_id}/funnel

GET /stores/{store_id}/heatmap

GET /stores/{store_id}/anomalies
```

---

## 7. Dashboard Layer

### Technology

* Streamlit
* Plotly

### Responsibilities

Visualize analytics through an interactive dashboard.

Features:

* KPI Cards
* Camera Analytics
* Revenue Analytics
* Funnel Visualization
* Heatmap Analytics
* Anomaly Monitoring
* Recent Events

---

# Data Flow

## Visitor Analytics Pipeline

```text
CCTV Footage
      ↓
YOLOv8 Detection
      ↓
ByteTrack Tracking
      ↓
Visitor Events
      ↓
SQLite + JSONL
      ↓
Analytics APIs
      ↓
Dashboard
```

---

## Sales Analytics Pipeline

```text
Sales CSV
      ↓
Purchase Events
      ↓
SQLite + JSONL
      ↓
Analytics APIs
      ↓
Dashboard
```

---

# Scalability Considerations

The current implementation is designed for hackathon-scale deployment.

Future production enhancements may include:

* Real-Time Video Streaming
* Kafka Event Streaming
* PostgreSQL Database
* Cloud Deployment
* Multi-Store Support
* Distributed Processing

---

# Design Principles

The system was designed with the following goals:

* Real-Time Analytics
* Modular Architecture
* Scalability Potential
* Lightweight Deployment
* Easy Debugging
* Maintainability
* End-to-End Demonstration Capability

The final architecture provides a balance between performance, simplicity, and rapid development while remaining extensible for future production deployment.
