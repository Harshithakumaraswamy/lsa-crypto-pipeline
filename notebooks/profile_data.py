
import json
from pathlib import Path
import pandas as pd


# -----------------------------------------
# 1. FIND ALL RAW JSON SNAPSHOTS
# -----------------------------------------

raw_folder = Path("data/raw")
files = sorted(raw_folder.glob("markets_*.json"))

print("=" * 50)
print("CRYPTOCURRENCY DATA PROFILING")
print("=" * 50)

print("\nNumber of snapshot files:", len(files))

if not files:
    print("No JSON snapshot files found.")
    raise SystemExit


# -----------------------------------------
# 2. OPEN THE LATEST SNAPSHOT
# -----------------------------------------

latest_file = files[-1]

with latest_file.open("r", encoding="utf-8") as file:
    snapshot = json.load(file)

# Support both old and new JSON formats
if isinstance(snapshot, dict):
    coin_records = snapshot.get("data", [])
elif isinstance(snapshot, list):
    coin_records = snapshot
else:
    raise ValueError("Unexpected JSON format.")

df = pd.DataFrame(coin_records)

print("\nLatest file:", latest_file.name)
print("Number of cryptocurrency records:", len(df))


# -----------------------------------------
# 3. DISPLAY FIRST FIVE RECORDS
# -----------------------------------------

print("\nFIRST FIVE CRYPTOCURRENCIES")
print(df.head().to_string())


# -----------------------------------------
# 4. CHECK COLUMN DATA TYPES
# -----------------------------------------

print("\nDATA TYPES")
print(df.dtypes.to_string())


# -----------------------------------------
# 5. CHECK MISSING VALUES
# -----------------------------------------

print("\nMISSING VALUES")
print(df.isnull().sum().to_string())


# -----------------------------------------
# 6. CHECK BASIC STATISTICS
# -----------------------------------------

print("\nBASIC STATISTICS")
print(df.describe().to_string())


# -----------------------------------------
# 7. CHECK NESTED ROI DATA
# -----------------------------------------

print("\nROI DATA")

if "roi" in df.columns:
    print(df["roi"].head().to_string())
else:
    print("ROI column not found.")


# -----------------------------------------
# 8. SNAPSHOT SUMMARY
# -----------------------------------------

print("\nSNAPSHOT SUMMARY")

for file_path in files:

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    # New format: JSON object containing "data"
    if isinstance(data, dict):
        record_count = len(data.get("data", []))

    # Old format: JSON list of cryptocurrencies
    elif isinstance(data, list):
        record_count = len(data)

    else:
        record_count = 0

    print(file_path.name, "-", record_count, "records")


# -----------------------------------------
# 9. FINISH
# -----------------------------------------

print("\nPROFILING COMPLETED SUCCESSFULLY!")
