"""Οι εγγραφές αποθηκεύονται στο data/records.csv."""
import csv

def save_records(records, path):
    """Write the header and one row per record to the CSV file at path; return how many records were written."""
"""Οι εγγραφές αποθηκεύονται στο data/records.csv."""
import csv


def save_records(records, path):
    """Write the header and one row per record to the CSV file at path; return how many records were written."""
    fieldnames = ["applicant", "number_of_children", "annual_income", "status"]
    count = 0
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow(record)
            count = count + 1
    return count