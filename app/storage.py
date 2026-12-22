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

def load_records(path):
    """
    Διαβάζει το CSV αρχείο στο path και επιστρέφει τις εγγραφές ως λίστα από λεξικά.
    Τα number_of_children και annual_income μετατρέπονται σε αριθμούς·
    αν σε μια γραμμή δεν μετατρέπονται, η γραμμή παραλείπεται.
    """
    records = []  # οι ορθές εγγραφές
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f): # το DictReader διαβάζει μόνο την πρώτη γραμμή ως header και σε κάθε επόμενη γραμμή επιστρέφει ένα λεξικό
            try:
                # μετατροπή των αριθμών από str -> int
                row["number_of_children"] = int(row["number_of_children"])
                row["annual_income"] = int(row["annual_income"])
            except (ValueError, TypeError):  # ValueError όσα δεν είναι αριθμός / TypeError όταν λείπει η στήλη ή η τιμή είναι None
                continue  # η γραμμή παραλείπεται 

            # αρνητικά παιδιά ή εισόδημα  -> παραλείπουμε τη γραμμή
            if row["number_of_children"] < 0 or row["annual_income"] < 0:
                continue

            records.append(row) 
    return records  # επιστρέφει τη λίστα· αν δεν υπάρχει καμία σωστή εγγραφή, επιστρέφει κενή λίστα []
