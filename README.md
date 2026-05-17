# GeoFlow - Spatial Data Analysis System

**BSAI301 Software Engineering Project - Team 15**

A three-layer spatial data analysis system with Streamlit web frontend, deployed via Docker. Visualizes geospatial intersections and analytics.

---

## What It Does

GeoFlow is a spatial data analysis tool that:
- Loads and visualizes geospatial datasets (GeoJSON, Shapefile, CSV)
- Computes spatial intersections between layers
- Generates analytical reports and visualizations
- Runs as an interactive web app via Streamlit

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Streamlit 1.x (Port 8501) |
| Backend | Python 3.11 |
| Geospatial | GeoPandas, Shapely, Fiona |
| Visualization | Matplotlib, Folium |
| Container | Docker (python:3.11-slim) |

---

## System Architecture

Three-layer design running in a single Python process:

1. **Presentation Layer** - Streamlit Web UI
2. **Business Logic Layer** - GeoProcessor, IntersectionEngine, AnalyticsEngine
3. **Data Layer** - File-based storage with caching

![Architecture](fig1_architecture.png)
![Data Flow](fig2_dataflow.png)
![Workflow](fig3_workflow.png)

---

## Quick Start

### Local
pip install -r requirements.txt
streamlit run app_intersection.py --server.port 8501

### Docker
docker build -t geoflow .
docker run -p 8501:8501 geoflow

---

## Project Structure
geoflow_figures_v2.py        - System architecture visualization
EX1_Team15_Project Proposal.pdf
EX1-Team15 Project Final Report.pdf
fig1_architecture.png, fig2_dataflow.png, fig3_workflow.png

---

## Team
Team 15 - BSAI301, Semester 2, 2024/2025
Macau University of Science and Technology
