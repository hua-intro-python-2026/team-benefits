from app.stats import monthly_total
from app.costs import FIRST_CHILD, SECOND_CHILD, NEXT_CHILD

"""
Δεδομένα για τα tests
δεν χρησιμοποιούμε το SAMPLE από το records.py γιατί έχει μόνο 1 approved αίτηση, ενώ  θέλουμε να ελέγξουμε όλες τις περιπτώσεις
π.χ  πολλές approved μαζί
π.χ και το 3ο παιδί (50€)
"""

APPS = [
    {"applicant": "Christina", "number_of_children": 1, "status": "approved"},
    {"applicant": "Haris", "number_of_children": 2, "status": "approved"},
    {"applicant": "Eleni", "number_of_children": 3, "status": "approved"},
    {"applicant": "John", "number_of_children": 5, "status": "approved"},
    {"applicant": "Manos", "number_of_children": 5, "status": "pending"},
    {"applicant": "Nikos", "number_of_children": 3,  "status": "rejected"},
]

# προσθέτει όλα τα ποσά, στην ουσία όμως αθροίζονται μόνο οι approved, οι rejected και οι pending πρέπει να ειανι == 0.0
def test_monthly_total_only_approved():
    """
    πρέπει να βγεί 1650
    | Christina -> 250 €
    | Haris -> 250 + 150 = 400€
    | Eleni -> 250 +150 + 50 = 450€
    |John -> 250 +150 +50+50+50 = 550€
    | Manos -> 0.0€
    | Nikos -> 0.0 €
    """
    assert monthly_total(APPS) == 4 * FIRST_CHILD + 3 * SECOND_CHILD + 4 * NEXT_CHILD


# ελέγχει ότι όταν προστίθενται οι rejected και pending πρέπει να ισούται με 0.0
def test_monthly_total_pending_and_rejected():
    assert monthly_total(APPS[4:6]) == 0.0


# Κενή λίστα
def test_monthly_total_empty():
    assert monthly_total([]) == 0.0