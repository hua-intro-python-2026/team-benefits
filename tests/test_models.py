import pytest

from app.models import Application


def test_four_children_amount():  # 4 παιδιά: 250 + 150 + 50 + 50 = 500
    application = Application("maria", 4, 18000, "approved")
    assert application.monthly_amount() == 500


def test_not_approved_application_gets_zero():  # pending και rejected παίρνουν 0.0
    pending = Application("maria", 2, 18000, "pending")
    rejected = Application("maria", 2, 18000, "rejected")
    assert pending.monthly_amount() == 0.0
    assert rejected.monthly_amount() == 0.0


def test_to_dict_has_the_csv_names():  # το λεξικό έχει τα ονόματα του CSV και τις σωστές τιμές
    application = Application("maria", 2, 18000, "approved")
    assert application.to_dict() == {
        "applicant": "maria",
        "number_of_children": 2,
        "annual_income": 18000,
        "status": "approved",
    }


def test_zero_children_and_zero_income_are_accepted():  # 0 παιδιά και 0 εισόδημα είναι έγκυρα, ποσό 0.0
    application = Application("nikos", 0, 0, "approved")
    assert application.monthly_amount() == 0.0


def test_invalid_values_are_rejected():  # κάθε λάθος τιμή βγάζει ValueError
    with pytest.raises(ValueError):
        Application("maria", 2, -1, "approved")    # αρνητικό εισόδημα
    with pytest.raises(ValueError):
        Application("maria", -1, 18000, "approved")  # αρνητικά παιδιά
    with pytest.raises(ValueError):
        Application("maria", 2.5, 18000, "approved")  # δεκαδικά παιδιά
    with pytest.raises(ValueError):
        Application("", 2, 18000, "approved")      # κενό όνομα
    with pytest.raises(ValueError):
        Application("maria", 2, 18000, "done")     # άγνωστη κατάσταση
def test_repr_shows_the_values():  # το κείμενο δείχνει τα στοιχεία της αίτησης
    application = Application("maria", 2, 18000, "approved")
    assert repr(application) == "Application('maria', 2, 18000, 'approved')"