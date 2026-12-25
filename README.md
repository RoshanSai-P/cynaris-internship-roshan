# AI/ML Engineering Internship — Week 1 Log

**Intern:** Roshan Sai Srikar Pujari  
**Organization:** Cynaris Solutions  
**Repository:** `cynaris-internship-roshan`

---

## Day 1: Environment Setup & Local Airbyte Deployment

- Configured local Python 3.12 virtual environment (`venv`) and project structure (`data/`, `docs/`, `src/`).
- Installed and launched local Airbyte instance at `http://localhost:8000` via `abctl` on Windows 11 / Docker Desktop.
- Verified running dashboard (`docs/day1_airbyte_running.png`).

## Day 2: Airbyte Core Architecture & ELT Fundamentals

- Studied Airbyte's modular connector architecture:
  - **Source Connectors:** Extract data from APIs, databases, and structured files (`File (CSV, JSON, Excel, Feather, Parquet)`).
  - **Destination Connectors:** Load raw/deduplicated records into warehouses or validation targets (`End-to-End Testing (/dev/null)`).
  - **Connections & Streams:** Map schemas, primary keys (`timestamp`), and sync modes (`Full refresh | Overwrite + Deduped`).
- Contrasted **ELT** (Extract -> Load -> Transform) with legacy ETL pipelines for modern ML feature engineering workflows.

## Day 3: Container Orchestration & Local Networking

- Explored Airbyte's local Kubernetes-in-Docker (`kind`) runtime (`airbyte-abctl-control-plane`) managed by `abctl`.
- Analyzed job orchestration via Temporal workers and container-to-host networking (`host.docker.internal`).
- Configured a local Python HTTP server on port `8080` to serve synthetic datasets to containerized connectors.

## Day 4: Synthetic Data Generation & End-to-End Pipeline Sync

- Generated a 120-row hourly regional energy dataset (`data/sample_dataset.csv`) using `pandas` and `numpy` with schema: `timestamp`, `region`, `solar_mw`, `wind_mw`, `demand_mw`, and `temp_c`.
- Built an Airbyte pipeline ingesting `sample_dataset.csv` with `timestamp` as the primary key and validated end-to-end ingestion of all 120 records (`docs/day4_airbyte_sync.png`).

## Day 5: Exploratory Data Analysis & Visualization

- Performed schema validation, null-value checks (0 missing values across 120 rows), and regional summary statistics using `pandas` (West led average solar output at 154.76 MW and demand at 328.20 MW).
- Generated multi-panel time-series and regional demand distribution plots (`docs/day5_eda_charts.png`) using `matplotlib` and `seaborn`.
