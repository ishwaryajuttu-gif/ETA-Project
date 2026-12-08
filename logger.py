# logger.py - saves every run to log.csv (Power BI reads this file) (Member 4)

import csv
import os
from datetime import datetime

import pandas as pd

# log.csv is created in the project root
LOG_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "log.csv")
LOG_COLUMNS = ["time", "output_type", "level", "input_chars", "output_chars",
               "verdict", "seconds", "success"]


def save_log(output_type, level, input_chars, output_chars, verdict, seconds, success,
             file=LOG_FILE):
    """Add one row to the log file (creates it with a header the first time)."""
    is_new = not os.path.exists(file)
    with open(file, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(LOG_COLUMNS)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), output_type, level,
                         input_chars, output_chars, verdict, round(seconds, 1), int(success)])


def load_log(file=LOG_FILE):
    if not os.path.exists(file):
        return pd.DataFrame(columns=LOG_COLUMNS)
    return pd.read_csv(file)


def get_stats(log):
    """Numbers shown on the 'Usage log' tab."""
    reviewed = log[log["verdict"].isin(["PASS", "FIXED"])]
    pass_rate = round((reviewed["verdict"] == "PASS").mean() * 100) if len(reviewed) else 0
    return {"runs": len(log), "avg_seconds": round(log["seconds"].mean(), 1),
            "pass_rate": pass_rate}
