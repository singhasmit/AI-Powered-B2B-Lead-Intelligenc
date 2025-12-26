import json 
from typing import List, Dict, Any
from pathlib import Path


def save_json(data: List[Dict], file_path: str = "output/lead.json") -> None:
    """
    Save the lead generation data to a JSON file.
    :param data: List of dictionaries containing lead information
    :param file_path: Path to the output JSON file
    :return: None
    """
    output_path = Path(file_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)  # Create output directory if it doesn't exist


    with open(output_path, "w", encoding='utf-8') as json_file:
        json.dump(data, json_file, indent=4)

    print(f"[INFO] Data saved to {output_path}")

