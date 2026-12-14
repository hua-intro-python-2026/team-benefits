from app.groups import applications_per_status

def test_counts_per_status():
    # Κανονική περίπτωση: 2 εγκεκριμένες και 1 σε εκκρεμότητα
    apps = [
        {"applicant": "maria",  "children": 2, "status": "approved"},
        {"applicant": "nikos",  "children": 1, "status": "pending"},
        {"applicant": "eleni",  "children": 3, "status": "approved"},
    ]
    assert applications_per_status(apps) == {"approved": 2, "pending": 1}

def test_single_status():
    # Όριο: μία μόνο αίτηση
    apps = [{"applicant": "zoe", "children": 1, "status": "rejected"}]
    assert applications_per_status(apps) == {"rejected": 1}

def test_empty_list():
    # Κενή λίστα
    assert applications_per_status([]) == {}