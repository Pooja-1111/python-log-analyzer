
from datetime import datetime


def read_log_file():
    file_path = "logs/system.log"

    with open(file_path, "r") as file:
        logs = [line for line in file if line.strip()]

    return logs


def extract_timestamp(log):
    timestamp = log[:19]

    try:
        date_time = datetime.strptime(
            timestamp, "%Y-%m-%d %H:%M:%S"
        )
        return date_time

    except ValueError:
        return None


def generate_report(total, errors, warnings, infos):

    report = f"""
===== LOG ANALYSIS REPORT =====

Total valid log entries: {total}

ERROR count: {errors}
WARNING count: {warnings}
INFO count: {infos}

===============================
"""

    return report
