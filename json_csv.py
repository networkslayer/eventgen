import json
import csv
import sys
from pathlib import Path

def json_to_csv(json_input_path, csv_output_path):
    # Load JSON file
    with open(json_input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Ensure data is a list of records
    if isinstance(data, dict):
        data = [data]
    elif not isinstance(data, list):
        raise ValueError("Unsupported JSON format. Must be a list or a dict.")

    # Flatten and write to CSV
    with open(csv_output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=set().union(*(d.keys() for d in data)))
        writer.writeheader()
        writer.writerows(data)

    print(f"✅ CSV written to: {csv_output_path}")

# Example usage: python json_to_csv.py input.json output.csv
if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python json_to_csv.py <input.json> <output.csv>")
    else:
        input_json = Path(sys.argv[1])
        output_csv = Path(sys.argv[2])
        json_to_csv(input_json, output_csv)
