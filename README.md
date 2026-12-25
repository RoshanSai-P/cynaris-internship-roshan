# AI/ML Engineering Internship — Week 1 Foundation

**Intern:** Roshan Sai Srikar Pujari  
**Organization:** Cynaris Solutions  
**Project:** Airbyte (`airbytehq/airbyte`)  
**Repository:** `cynaris-internship-roshan`

---

## Day 1: Environment Setup & Local Airbyte Deployment

- Created workspace `ai-ml-internship`, activated Python 3.12 `venv`, and cloned `https://github.com/airbytehq/airbyte.git`.
- Launched local Airbyte at `http://localhost:8000` via `abctl` on Windows 11 / Docker Desktop (`run-ab-platform.sh` is deprecated in newer Airbyte releases).
- **Deliverable Proof:** `docs/day1_airbyte_running.png`

---

## Day 2: Codebase Structure & Configuration Mapping

- **Top-Level Workspace Directories:**
  - `airbyte/` — Cloned upstream Airbyte source repository (platform services, connectors, and Python CDK).
  - `data/` — Local synthetic and sample datasets (`sample_dataset.csv`).
  - `docs/` — Architecture notes, dashboard screenshots, and EDA visualizations.
  - `venv/` — Isolated Python 3.12 virtual environment.
- **Main Entry Points & Key Python Modules:**
  - Platform Entry Point: `abctl` local control-plane orchestrator (`airbyte-abctl-control-plane`) and `airbyte-webapp` (`localhost:8000`).
  - `airbyte/airbyte-cdk/python/airbyte_cdk/entrypoint.py` — Core CLI entry point (`launch()`) executing Python source/destination connector commands (`spec`, `check`, `discover`, `read`, `write`).
  - `airbyte/airbyte-cdk/python/airbyte_cdk/sources/abstract_source.py` — Base `AbstractSource` class managing stream discovery, state checkpoints, and record slicing.
  - `airbyte/airbyte-cdk/python/airbyte_cdk/models/airbyte_protocol.py` — Pydantic data models defining `AirbyteMessage`, `AirbyteRecordMessage`, and `ConfiguredAirbyteCatalog`.
- **Configuration & Environment Variables:**
  - Managed via `abctl` Helm/Kubernetes values (`~/.airbyte/abctl/`), Docker Compose `.env` templates in `airbyte/`, and connector-specific `secrets/config.json` files.

---

## Day 3: Data Flow & NumPy Usage Analysis

- **Input:** Structured files (`CSV`, `JSON`, `Parquet`), REST APIs, databases, and event streams ingested via Source connectors.
- **Processing:** Containerized Airbyte workers serialize rows into `AirbyteRecordMessage` JSON streams, validate schemas against the configured catalog, and apply primary-key deduplication (`timestamp`).
- **Output:** Synced tables/streams in target destinations (`End-to-End Testing (/dev/null)`), sync job telemetry logs, and analytical reports.
- **NumPy Usage in Codebase:** Searching `import numpy` across `airbyte/airbyte-integrations/` shows `numpy` is used inside Python connectors (such as `source-faker`, `source-file`, and PyAirbyte/data-type converters) for vectorized numerical array generation, NaN/null coercion, and schema type inference.

### ASCII Data Flow Diagram

```text
+-----------------------+      HTTP / File Stream      +-----------------------------+
|  data/sample_dataset  | ---------------------------> |  Airbyte Source Connector   |
|  (120 hourly rows)    |                              |  (File: CSV/JSON/Parquet)   |
+-----------------------+                              +--------------+--------------+
                                                                      |
                                                       AirbyteRecordMessage (JSON)
                                                                      v
+-----------------------+     Deduplicated Stream      +-----------------------------+
|  Destination Target   | <--------------------------- |  Temporal Worker & Schema   |
|  (/dev/null Validator)|                              |  Validator (PK: timestamp)  |
+-----------------------+                              +-----------------------------+
```

---

## Day 4: Sample Dataset Ingestion & Pandas Inspection

- **Dataset:** `data/sample_dataset.csv` — Synthetic hourly regional energy telemetry dataset (120 rows, 6 columns).
- **Schema & Columns:** `timestamp` (datetime/string PK), `region` (`North`, `South`, `East`, `West`), `solar_mw` (float64), `wind_mw` (float64), `demand_mw` (float64), `temp_c` (float64).
- **Pandas Inspection Summary:**
  - `df.shape`: `(120, 6)` with `0` missing/null values across all columns.
  - `df.describe()` highlights: `solar_mw` mean `144.88 MW` (max `247.38`), `wind_mw` mean `109.48 MW`, `demand_mw` mean `324.97 MW` (max `447.63`), `temp_c` mean `27.75 °C`.
  - Regional averages (`groupby('region').mean()`): West recorded the highest mean solar generation (`154.76 MW`) and mean energy demand (`328.20 MW`).
- **Deliverable Proof:** `docs/day4_airbyte_sync.png` & `data/sample_dataset.csv`

---

## Day 5: Data Visualization & Key Observations

- Generated multi-panel time-series and regional demand distribution plots (`docs/week1_output.png`) using `matplotlib` and `seaborn`.
- **3 Key Observations:**
  1. **Diurnal Solar Generation Cycle:** `solar_mw` follows a pronounced daytime curve peaking around midday and dropping to `0 MW` overnight, whereas `wind_mw` remains active across nighttime hours.
  2. **Consistent Base-Load Demand:** Total regional `demand_mw` fluctuates between `202.71 MW` and `447.63 MW` (mean `324.97 MW`), consistently exceeding individual renewable output and highlighting baseload balancing needs.
  3. **Regional Generation & Demand Variance:** Across the 4 regions, West exhibits the highest average solar yield (`154.76 MW`) and highest mean demand (`328.20 MW`), while East shows the highest average wind output (`117.58 MW`).
- **Deliverable Proof:** `docs/week1_output.png`
