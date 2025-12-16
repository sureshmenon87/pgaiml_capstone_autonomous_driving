import os
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# PATHS
# -----------------------------
DATA_PATH = "dataset/Tesla - Deaths.csv"
PLOTS_DIR = "plots"
OUTPUT_DIR = "outputs"

os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv(DATA_PATH)

# -----------------------------
# PRELIMINARY INSPECTION
# -----------------------------
print("\n--- DATA INFO ---")
print(df.info())

print("\n--- MISSING VALUES ---")
print(df.isna().sum())

print("\n--- DUPLICATES ---")
print(df.duplicated().sum())

df = df.drop_duplicates()

# -----------------------------
# CLEANING & STANDARDIZATION
# -----------------------------
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Year"] = df["Date"].dt.year

# Normalize boolean-like columns
bool_columns = [
    "Autopilot Engaged",
    "Verified Autopilot Death",
    "Occupant Death",
    "Pedestrian/Cyclist"
]

see_cols = [c for c in bool_columns if c in df.columns]
for col in see_cols:
    df[col] = df[col].astype(str).str.lower().isin(["true", "yes", "1"])

# Numeric deaths
if "Number of Deaths" in df.columns:
    df["Number of Deaths"] = pd.to_numeric(df["Number of Deaths"], errors="coerce").fillna(0)

# -----------------------------
# REMOVE IRRELEVANT COLUMNS
# -----------------------------
irrelevant_cols = [
    "Notes", "Source", "Link", "Unnamed: 0"
]
df = df.drop(columns=[c for c in irrelevant_cols if c in df.columns], errors="ignore")

# -----------------------------
# EDA: EVENTS OVER TIME
# -----------------------------
if "Year" in df.columns:
    events_by_year = df.groupby("Year").size()
    events_by_year.plot(kind="bar", title="Events per Year")
    plt.tight_layout()
    plt.savefig(f"{PLOTS_DIR}/events_per_year.png")
    plt.close()

# -----------------------------
# EVENTS BY COUNTRY / STATE
# -----------------------------
if "Country" in df.columns:
    df["Country"].value_counts().head(10).plot(kind="bar", title="Top Countries")
    plt.tight_layout()
    plt.savefig(f"{PLOTS_DIR}/events_by_country.png")
    plt.close()

if "State" in df.columns:
    df["State"].value_counts().head(10).plot(kind="bar", title="Top States")
    plt.tight_layout()
    plt.savefig(f"{PLOTS_DIR}/events_by_state.png")
    plt.close()

# -----------------------------
# DEATH ANALYSIS
# -----------------------------
summary = {}

summary["total_events"] = len(df)

if "Number of Deaths" in df.columns:
    summary["total_deaths"] = df["Number of Deaths"].sum()
    summary["avg_deaths_per_event"] = df["Number of Deaths"].mean()

if "Occupant Death" in df.columns:
    summary["events_with_occupant_death"] = df["Occupant Death"].sum()

if "Pedestrian/Cyclist" in df.columns:
    summary["events_with_pedestrian_or_cyclist"] = df["Pedestrian/Cyclist"].sum()

if {"Occupant Death", "Pedestrian/Cyclist"}.issubset(df.columns):
    summary["events_with_both"] = df[
        (df["Occupant Death"]) & (df["Pedestrian/Cyclist"])
    ].shape[0]

# -----------------------------
# COLLISION ANALYSIS
# -----------------------------
if "Collision Type" in df.columns:
    df["Collision Type"].value_counts().plot(kind="bar", title="Collision Types")
    plt.tight_layout()
    plt.savefig(f"{PLOTS_DIR}/collision_types.png")
    plt.close()

# -----------------------------
# MODEL DISTRIBUTION
# -----------------------------
if "Tesla Model" in df.columns:
    df["Tesla Model"].value_counts().plot(kind="bar", title="Events by Tesla Model")
    plt.tight_layout()
    plt.savefig(f"{PLOTS_DIR}/events_by_model.png")
    plt.close()

# -----------------------------
# VERIFIED AUTOPILOT DEATHS
# -----------------------------
if "Verified Autopilot Death" in df.columns:
    df["Verified Autopilot Death"].value_counts().plot(
        kind="bar", title="Verified Autopilot Deaths"
    )
    plt.tight_layout()
    plt.savefig(f"{PLOTS_DIR}/verified_autopilot_deaths.png")
    plt.close()

# -----------------------------
# SAVE SUMMARY
# -----------------------------
summary_df = pd.DataFrame(list(summary.items()), columns=["Metric", "Value"])
summary_df.to_csv(f"{OUTPUT_DIR}/summary_tables.csv", index=False)

print("\n--- SUMMARY ---")
print(summary_df)

print("\n✅ Part-2 EDA completed successfully.")
