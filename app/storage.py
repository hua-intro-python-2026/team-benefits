"""Οι εγγραφές αποθηκεύονται στο data/records.csv."""
import csv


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
            except ValueError: # αν δεν είναι int εμφανίζει  ValueError
                continue  # εάν δεν συμφωνει με τα παραπάνω κρητήρια τότε δεν κρατάει τη συγκεκριμένη εγγραφη στη λίστα και συνεχίζει με την επόμενη
            records.append(row)  # αν και τα δύο πεδία γίνουν πλέον int, τότε τα προσθέτει στη λίστα 
    return records  # επιστρέφει τη λίστα. Αν δεν γράψει καμία εγγραφή θα την επιστρέψει κενή