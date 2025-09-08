"""
this class is used to log metadata of the downloaded files in a structured format such as CSV or JSON.
"""

import pandas as pd
from typing import List, Dict, Union
import os


class DataLogger:
    def __init__(self, log_file: str):
        self.log_file = log_file
        self.data: List[Dict[str, Union[str, int, float]]] = []
        self._load_existing_log()

    def _load_existing_log(self):
        if os.path.exists(self.log_file):
            try:
                if self.log_file.endswith(".csv"):
                    self.data = pd.read_csv(self.log_file).to_dict(orient="records")
                elif self.log_file.endswith(".json"):
                    self.data = pd.read_json(self.log_file).to_dict(orient="records")
            except Exception as e:
                print(f"Error loading existing log file: {e}")

    def log(self, entry: Dict[str, Union[str, int, float]]):
        self.data.append(entry)
        self._save_log()

    def _save_log(self):
        try:
            if self.log_file.endswith(".csv"):
                df = pd.DataFrame(self.data)
                df.to_csv(self.log_file, index=False)
            elif self.log_file.endswith(".json"):
                df = pd.DataFrame(self.data)
                df.to_json(self.log_file, orient="records", lines=True)
        except Exception as e:
            print(f"Error saving log file: {e}")

    def get_logs(self) -> List[Dict[str, Union[str, int, float]]]:
        return self.data
