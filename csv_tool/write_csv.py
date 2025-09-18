from typing import List
from pydantic import BaseModel
import pandas as pd
import os
from datetime import datetime

from selenium_tool.dto.CpuDto import CpuDto


def write_csv(data: List[BaseModel], filename: str = "output.csv", prefix_datetime: bool = True):
    if not data:
        print("No data to write.")
        return

    # Convert list of BaseModel instances to dictionaries
    data_dicts = [item.model_dump() for item in data]
    df = pd.DataFrame(data_dicts)

    # Define output directory
    output_dir = os.path.join(os.getcwd(), "../output")  # change to desired path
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
    df.to_csv(output_file, index=False)
    print(f"Data written to {os.path.abspath(output_file)}")


