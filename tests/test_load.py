from app.storage import load_records  

HEADER = "applicant,number_of_children,annual_income,status\n"


def test_load_records_right_converts_numbers(tmp_path):
    """
    έλεγχος ότι η load_records:
    - διαβάζει όλες τις γραμμές
    - επιστρέφει λίστα με λεξικά (ένα λεξικό για κάθε γραμμή)
    - μετατρέπει τα number_of_children και annual_income σε int
    """
    data = tmp_path / "records.csv"  # αρχείο που στη συνέχεια σβήνεται μετά το test
    data.write_text(HEADER + "maria,2,18000,approved\nnikos,1,32000,rejected\n", encoding="utf-8")  # γράφουμε στο αρχείο το header και 2 εγγραφές
    assert load_records(data) == [  # θα πρέπει να φέρει την παρακάτω λίστα
        {"applicant": "maria", "number_of_children": 2, "annual_income": 18000, "status": "approved"}, 
        {"applicant": "nikos", "number_of_children": 1, "annual_income": 32000, "status": "rejected"},
    ]


def test_load_records_empty_list(tmp_path):
    """
    αρχείο που έχει μόνο header χωρίς καμία εγγραφή
     πρέπει να επιστρέψει κενή λίστα []
    """
    data = tmp_path / "records.csv"
    data.write_text(HEADER, encoding="utf-8")  # μόνο header
    assert load_records(data) == []  # καμία εγγραφή -> κενή λίστα


def test_load_records_not_int_children(tmp_path):
    """
    το number_of_children δεν είναι int 
    """
    data = tmp_path / "records.csv"
    data.write_text(HEADER + "maria,two,18000,approved\neleni,3,15000,pending\n", encoding="utf-8")  # two -> value error
    assert load_records(data) == [  # καταγράφεται μόνο η ελένη
        {"applicant": "eleni", "number_of_children": 3, "annual_income": 15000, "status": "pending"},
    ]


def test_load_records_not_int_annual_income(tmp_path):
    """
    το annual_income δεν είναι αριθμός int
    """
    data = tmp_path / "records.csv"
    data.write_text(HEADER + "maria,2,lots,approved\neleni,3,15000,pending\n", encoding="utf-8")  # "lots" ->  value error
    assert load_records(data) == [  # καταγράφεται μόνο η eleni
        {"applicant": "eleni", "number_of_children": 3, "annual_income": 15000, "status": "pending"},
    ]

def test_load_records_missing_column(tmp_path):
    """
    γραμμή με λιγότερες στήλες (maria,2) -> παραλείπεται
    το DictReader βάζει None στα πεδία που λείπουν και το int(None) εμφανίζει TypeError
    """
    data = tmp_path / "records.csv"
    data.write_text(HEADER + "maria,2\neleni,3,15000,pending\n", encoding="utf-8")  # η maria δεν έχει εισόδημα και status
    assert load_records(data) == [  # καταγράφεται μόνο η eleni
        {"applicant": "eleni", "number_of_children": 3, "annual_income": 15000, "status": "pending"},
    ]


def test_load_records_negative_numbers(tmp_path):
    # αρνητικά παιδιά ή αρνητικό εισόδημα -> η γραμμή παραλείπεται
    data = tmp_path / "records.csv"
    data.write_text(
        HEADER
        + "eleni,-1,15000,pending\n"   # αρνητικά παιδιά
        + "maria,2,-500,approved\n"   # αρνητικό εισόδημα
        + "nikos,1,32000,rejected\n",  # σωστή γραμμή
        encoding="utf-8",
    )
    assert load_records(data) == [  # καταγράφεται μόνο ο nikos
        {"applicant": "nikos", "number_of_children": 1, "annual_income": 32000, "status": "rejected"},
    ]