from app.filters import applications_with_status

# Δεδομένα για τα tests
APPS = [
    {"applicant": "maria",  "number_of_children": 2, "status": "approved"},
    {"applicant": "nikos",  "number_of_children": 1, "status": "pending"},
    {"applicant": "eleni",  "number_of_children": 3, "status": "approved"},
    {"applicant": "manolis",  "number_of_children": 2, "status": "rejected"},
]

def test_two_approved_in_order():
    # Κανονική περίπτωση: δύο εγκεκριμένες, με την αρχική σειρά
    result = applications_with_status(APPS, "approved")
    assert [a["applicant"] for a in result] == ["maria", "eleni"]

def test_status_that_does_not_exist():
    # Status που δεν υπάρχει στη λίστα
    assert applications_with_status(APPS, "cancelled") == []

def test_empty_list():
    # Κενή λίστα αιτήσεων
    assert applications_with_status([], "approved") == []

def test_returns_new_list():
    # Η συνάρτηση φτιάχνει νέα λίστα και δεν αλλάζει την αρχική
    result = applications_with_status(APPS, "pending")
    assert result is not APPS
    assert len(APPS) == 4