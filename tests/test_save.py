from app.storage import save_records

HEADER = "applicant,number_of_children,annual_income,status\n"


def test_writes_header_and_one_row_per_record(tmp_path):
    data = tmp_path / "records.csv"
    records = [
        {"applicant": "maria", "number_of_children": 2, "annual_income": 18000, "status": "approved"},
        {"applicant": "nikos", "number_of_children": 1, "annual_income": 32000, "status": "rejected"},
        {"applicant": "eleni", "number_of_children": 3, "annual_income": 15000, "status": "pending"},
    ]
    expected = (
        HEADER
        + "maria,2,18000,approved\n"
        + "nikos,1,32000,rejected\n"
        + "eleni,3,15000,pending\n"
    )

    result = save_records(records, data)
    content = data.read_text(encoding="utf-8")

    assert result == 3, (
        f"Δόθηκαν 3 αιτήσεις για αποθήκευση, αλλά η save_records "
        f"επέστρεψε {result!r} αντί για 3 (πλήθος αιτήσεων που γράφτηκαν)."
    )
    assert content == expected, (
        "Το αρχείο δεν έχει τη μορφή που αναμένουμε "
        "των στηλών και μετά μία γραμμή ανά αίτηση.\n"
        f"Περιμέναμε:\n{expected}\nΒρέθηκε:\n{content}"
    )


def test_empty_list_writes_only_header(tmp_path):
    data = tmp_path / "records.csv"

    result = save_records([], data)
    content = data.read_text(encoding="utf-8")

    assert result == 0, (
        f"Δεν δόθηκε καμία αίτηση, άρα η save_records έπρεπε να επιστρέψει 0, "
        f"αλλά επέστρεψε {result!r}."
    )
    assert content == HEADER, (
        "Με κενή λίστα αιτήσεων, το αρχείο πρέπει να έχει μόνο τη γραμμή "
        "με τα ονόματα των στηλών.\n"
        f"Περιμέναμε:\n{HEADER}\nΒρέθηκε:\n{content}"
    )


def test_second_save_replaces_old_content(tmp_path):
    data = tmp_path / "records.csv"
    save_records([
        {"applicant": "maria", "number_of_children": 2, "annual_income": 18000, "status": "approved"},
        {"applicant": "nikos", "number_of_children": 1, "annual_income": 32000, "status": "rejected"},
    ], data)
    expected = HEADER + "eleni,3,15000,pending\n"

    result = save_records([
        {"applicant": "eleni", "number_of_children": 3, "annual_income": 15000, "status": "pending"},
    ], data)
    content = data.read_text(encoding="utf-8")

    assert result == 1, (
        f"Στη δεύτερη αποθήκευση δόθηκε 1 αίτηση, αλλά η save_records "
        f"επέστρεψε {result!r} αντί για 1."
    )
    assert content == expected, (
        "Η δεύτερη αποθήκευση πρέπει να αντικαθιστά το αρχείο, όχι να προσθέτει "
        "στο τέλος. Οι παλιές αιτήσεις (maria, nikos) δεν έπρεπε να υπάρχουν πια.\n"
        f"Περιμέναμε:\n{expected}\nΒρέθηκε:\n{content}"
    )

def test_extra_field(tmp_path):
    data = tmp_path / "records.csv"
    records = [
        {"applicant": "maria", "number_of_children": 2, "annual_income": 18000, "status": "approved", "age": 40},
    ]

    try:
        result = save_records(records, data)
    except ValueError:
        return  # το "age" δεν είναι στα fieldnames -> ValueError

    assert False, (
        f"Δόθηκε αίτηση με έξτρα πεδίο (age), αλλά η save_records επέστρεψε {result!r} αντί να την απορρίψει με ValueError."
    )


def test_missing_field(tmp_path):
    data = tmp_path / "records.csv"
    records = [
        {"applicant": "maria", "number_of_children": 2, "annual_income": 18000},
    ]
    expected = HEADER + "maria,2,18000,\n"  # το status λείπει -> μένει κενό μετά το τελευταίο κόμμα

    result = save_records(records, data)
    content = data.read_text(encoding="utf-8")

    assert result == 1, (
        f"Δόθηκε 1 αίτηση χωρίς status, αλλά η save_records επέστρεψε {result!r} αντί για 1."
    )

    assert content == expected, (
        "Δόθηκε αίτηση χωρίς status, οπότε η 4η στήλη έπρεπε να μείνει κενή μετά το τελευταίο κόμμα.\n"
        f"Περιμέναμε:\n{expected}\nΒρέθηκε:\n{content}"
    )