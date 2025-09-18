from typing import List, Dict
import pandas as pd
import os
from datetime import datetime

def write_csv_parse_list_dict(data: List[Dict[str, str]], filename: str = "output.csv", prefix_datetime: bool = True):
    if not data:
        print("No data to write.")
        return

    # Create DataFrame directly from list of dicts
    df = pd.DataFrame(data)

    # Define output directory
    output_dir = os.path.join(os.getcwd(), "../output")  # adjust if needed
    os.makedirs(output_dir, exist_ok=True)

    # Add datetime prefix if requested
    if prefix_datetime:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{filename}"

    # Ensure filename ends with .csv
    if not filename.lower().endswith(".csv"):
        filename += ".csv"

    # Build full file path
    output_file = os.path.join(output_dir, filename)

    # Write CSV
    df.to_csv(output_file, index=False, encoding="utf-8-sig")  # utf-8-sig avoids Excel weirdness
    print(f"Data written to {os.path.abspath(output_file)}")
