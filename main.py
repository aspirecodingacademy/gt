"""Task auto-scheduler.

Reads tasks from a CSV, gives each an importance score, and prints them
best-first. A task's score is the sum of two parts:

    score = score_due_date(...) + score_size(...)
"""

import csv
from datetime import date

CSV_PATH = "data/tasks.sample.csv"


def load_tasks(csv_path):
    """Read the CSV and return a list of task dictionaries."""
    tasks = []
    with open(csv_path, newline="") as file:
        for row in csv.DictReader(file):
            task = {
                "name": row["name"],
                "due_date": date.fromisoformat(row["due_date"]),
                "size": row["size"],
            }
            tasks.append(task)
    return tasks


def days_until(due_date):
    """Return how many days away due_date is (0 if today, negative if it already passed)."""
    return (due_date - date.today()).days


def main():
    pass


main()
