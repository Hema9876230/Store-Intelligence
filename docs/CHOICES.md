# Engineering Decisions

This document describes the major engineering decisions taken while building the Store Intelligence System for the Purplle Tech Challenge 2026.

---

# Decision 1: YOLOv8 for Customer Detection

## Alternatives Considered

* Faster R-CNN
* SSD (Single Shot Detector)
* YOLOv5

---

## Why YOLOv8 Was Selected

YOLOv8 was selected because it provides an excellent balance between:

* Detection Accuracy
* Real-Time Inference Speed
* Ease of Integration
* Deployment Simplicity

The retail analytics pipeline requires processing multiple CCTV streams efficiently while maintaining high detection quality.

YOLOv8 provides:

* Faster inference compared to Faster R-CNN
* Better real-time suitability
* Improved usability compared to older YOLO versions
* Strong community support
* Easy Python integration

---

## Tradeoffs

### Advantages

* Real-time inference capability
* Lightweight deployment
* High detection performance
* Simple API integration

### Limitations

* Slightly lower accuracy than heavy two-stage detectors in some scenarios
* Performance depends on camera quality and lighting conditions

---

# Decision 2: ByteTrack for Multi-Object Tracking

## Alternatives Considered

* DeepSORT
* SORT

---

## Why ByteTrack Was Selected

ByteTrack was chosen because it provides:

* Better tracking stability
* Reduced ID switching
* High real-time performance
* Easy integration with YOLOv8

Retail environments contain multiple moving customers, partial occlusions, and crowded scenes. Maintaining consistent visitor IDs is important for analytics quality.

ByteTrack performs well in such environments while remaining lightweight enough for real-time processing.

---

## Tradeoffs

### Advantages

* Better ID consistency
* Fast processing speed
* Works well with YOLO detections
* Suitable for crowded environments

### Limitations

* No appearance embeddings like DeepSORT
* Tracking quality depends heavily on detection quality

---

# Decision 3: FastAPI for Backend APIs

## Alternatives Considered

* Flask
* Django

---

## Why FastAPI Was Selected

FastAPI was selected because it enables rapid development of high-performance APIs with automatic documentation support.

The project required:

* Fast API development
* REST endpoint exposure
* Swagger documentation
* Lightweight architecture

FastAPI provides:

* Automatic OpenAPI/Swagger generation
* Async support
* High performance
* Clean request validation using Pydantic

---

## Tradeoffs

### Advantages

* Faster development
* Automatic API documentation
* Excellent developer experience
* Strong typing support

### Limitations

* Smaller ecosystem compared to Django
* More modern framework with fewer legacy integrations

---

# Decision 4: SQLite for Persistent Storage

## Alternatives Considered

* MongoDB
* PostgreSQL
* Pure JSONL Storage

---

## Why SQLite Was Selected

SQLite was chosen because it provides lightweight persistent storage without requiring external database setup.

The project needed:

* Local persistent event storage
* Simple deployment
* Fast prototyping
* Minimal operational overhead

SQLite allows the system to store visitor events and retrieve analytics efficiently while remaining portable and easy to debug.

---

## Tradeoffs

### Advantages

* Zero configuration
* Lightweight
* Portable
* Easy local development

### Limitations

* Not ideal for large-scale distributed deployments
* Limited concurrency support

---

# Decision 5: JSONL Event Streams

## Alternatives Considered

* CSV
* Kafka
* RabbitMQ

---

## Why JSONL Was Selected

JSONL was used for event stream generation because it is:

* Human-readable
* Easy to debug
* Lightweight
* Streaming-friendly

Each line represents an independent event object, making it convenient for analytics pipelines and event replay.

This approach simplified hackathon-scale development while preserving event-driven architecture concepts.

---

## Tradeoffs

### Advantages

* Easy debugging
* Append-friendly
* Lightweight event storage
* Simple integration with Python

### Limitations

* Not optimized for large-scale streaming systems
* No built-in event durability guarantees

---

# Decision 6: Streamlit for Dashboard Visualization

## Alternatives Considered

* React Dashboard
* Dash
* Tableau

---

## Why Streamlit Was Selected

Streamlit was selected because it enables rapid development of interactive analytics dashboards directly in Python.

The project required:

* Fast dashboard development
* Interactive visualizations
* Easy integration with FastAPI
* Plotly chart support

Streamlit significantly reduced frontend development complexity while providing a clean UI for analytics presentation.

---

## Tradeoffs

### Advantages

* Extremely fast development
* Native Python integration
* Interactive visualizations
* Easy deployment

### Limitations

* Less customizable than React
* Not ideal for highly complex frontend applications

---

# Overall Engineering Philosophy

The system was designed with the following priorities:

* Real-Time Analytics
* Lightweight Deployment
* Rapid Prototyping
* Modular Architecture
* Scalability Potential
* Easy Debugging
* End-to-End Demonstration Capability

The final architecture balances performance, simplicity, maintainability, and hackathon development speed.
