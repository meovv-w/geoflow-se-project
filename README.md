# GeoFlow — Spatial Data Analysis System

**BSAI301 Software Engineering Project — Team 15**

A three-layer spatial data analysis system with Streamlit web frontend, deployed via Docker.

## Project Structure

```
├── geoflow_figures_v2.py      # System architecture & data flow visualization
├── EX1_Team15_Project Proposal.pdf
├── EX1-Team15 Project Final Report.pdf
├── fig1_architecture.png
├── fig2_dataflow.png
└── fig3_workflow.png
```

## Tech Stack

- **Frontend:** Streamlit 1.x (Port 8501)
- **Backend:** Python 3.11
- **Container:** Docker (python:3.11-slim + libgl1/libglib2.0-0)
- **Visualization:** Matplotlib, GeoPandas

## Architecture

Three-layer design running in a single Python process:

1. **Presentation Layer** — Streamlit Web UI (`app_intersection.py`)
2. **Business Logic Layer** — GeoProcessor, IntersectionEngine, AnalyticsEngine
3. **Data Layer** — File-based storage with caching via `st.cache_resource`

## Usage

```bash
# Run the Streamlit app
streamlit run app_intersection.py --server.port 8501

# Or build and run with Docker
docker build -t geoflow .
docker run -p 8501:8501 geoflow
```

## Team

**Team 15** — BSAI301, Semester 2, 2024/2025
