# 📊 Part 2: Analysis of Tesla Autopilot Usage and Death Events

## Project Overview

This part of the capstone project focuses on **exploratory data analysis (EDA)** of Tesla-related fatal accident events, with special attention to **Autopilot involvement**, **victim types**, **collision characteristics**, and **temporal and geographic trends**.

The objective is **descriptive analysis**, not causal inference.
All findings are based strictly on the available dataset and are intended to identify **patterns, distributions, and frequencies**.

---

## Dataset Description

- **Source:** Tesla-related fatal accident records (CSV format)
- **File:** `Tesla - Deaths.csv`
- **Scope:**

  - Death events involving Tesla vehicles
  - Includes both Autopilot-engaged and non-Autopilot cases
  - Covers multiple countries, states, vehicle models, and years

> ⚠️ **Note:**
> The dataset is based on reported and verified incidents and **does not represent all Tesla accidents globally**. Results should be interpreted as **descriptive statistics**, not risk estimates.

---

## Tools & Technologies

- **Language:** Python
- **Libraries:**

  - `pandas` – data manipulation and analysis
  - `matplotlib` – visualization

- **Execution:** Python script (`tesla_eda.py`)
- **Environment:** Script-based (no notebooks), reproducible outputs

---

## Folder Structure

```
Part_2_Analyze_Auto_Pilot_Usage/
├── data/
│   └── Tesla - Deaths.csv
├── plots/
│   └── (all generated charts)
├── outputs/
│   └── summary_tables.csv
├── tesla_eda.py
└── README.md
```

---

## Project Tasks & Implementation

### 1. Preliminary Data Inspection and Cleaning

#### a. Data Inspection

The following checks were performed:

- Data types for each column
- Missing values across all fields
- Duplicate records

Actions taken:

- Duplicate rows removed
- Invalid or malformed date entries handled safely
- Numeric fields (e.g., number of deaths) converted to proper numeric types

#### b. Removal of Irrelevant Columns

Columns not contributing to analysis (such as links, notes, or unnamed index columns) were removed to:

- Reduce noise
- Improve clarity
- Focus on analytical relevance

---

### 2. Exploratory Data Analysis (EDA)

#### a. Event Distribution Over Time and Geography

The analysis includes:

- **Number of events per year**
- **Distribution of events by country**
- **Distribution of events by state (where available)**

These analyses help identify:

- Temporal trends in reported incidents
- Geographic concentration of events

Visual outputs:

- Bar charts for yearly, country-wise, and state-wise distributions

---

#### b. Analysis of Death-Related Aspects

The following questions were addressed:

##### • Number of victims (deaths) in each accident

- Computed total deaths
- Calculated average deaths per event

##### • How many times Tesla drivers died

- Events involving **occupant deaths** were identified and counted

##### • Proportion of events with one or more occupant deaths

- Binary indicators were used to compute frequency of occupant fatalities

##### • Distribution of events involving cyclists or pedestrians

- Events where the vehicle hit a **pedestrian or cyclist** were isolated and counted

##### • Incidents involving both occupants and pedestrians/cyclists

- Events where **both** occupant(s) and pedestrian/cyclist fatalities occurred were identified

##### • Frequency of Tesla collisions with other vehicles

- Collision types were analyzed where collision data was available
- Event counts by collision category were visualized

---

### 3. Distribution Across Tesla Models

The analysis includes:

- Frequency of fatal events grouped by **Tesla vehicle model**
- Identification of models appearing most frequently in reported events

This is a **count-based distribution**, not normalized by vehicle population.

---

### 4. Verified Tesla Autopilot Deaths

- Events marked as **verified Autopilot-related deaths** were isolated
- Distribution of:

  - Autopilot-verified vs non-verified events

- Visualization generated to show comparative frequency

---

## Outputs Generated

### Plots

Saved under `plots/`:

- Events per year
- Events by country
- Events by state
- Collision type distribution
- Events by Tesla model
- Verified Autopilot death distribution

### Summary Tables

Saved under `outputs/summary_tables.csv`, including:

- Total number of events
- Total number of deaths
- Average deaths per event
- Count of occupant deaths
- Count of pedestrian/cyclist deaths
- Count of combined fatality events

---

## Key Notes & Limitations

- This analysis is **descriptive**, not predictive
- Dataset size and reporting bias may affect conclusions
- No causal relationship between Autopilot and fatalities is claimed
- Vehicle usage rates and exposure data are not included

---

## How to Run the Analysis

From the `Part_2_Analyze_Auto_Pilot_Usage` directory:

```bash
python tesla_eda.py
```

Outputs will be generated automatically in:

- `plots/`
- `outputs/`

---

## Conclusion

This analysis provides a **structured, transparent exploration** of Tesla-related fatal accident data, addressing all required project tasks.
The results serve as a foundation for understanding **patterns, distributions, and characteristics** of reported incidents involving Tesla vehicles and Autopilot usage.

---
