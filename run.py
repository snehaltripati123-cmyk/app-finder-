import os
from processor.pipeline import process_csv
import json

data_folder = "data"

all_records = []

for file in os.listdir(data_folder):
    if file.endswith(".csv"):
        path = os.path.join(data_folder, file)
        print(f"Processing: {file}")

        records = process_csv(path)
        all_records.extend(records)

with open("output.json", "w") as f:
    json.dump(all_records, f, indent=2)

print("All files processed!")
