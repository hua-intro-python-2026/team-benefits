import pytest

from datetime import date

from app.rules import (
    age_factor,
    large_family_increase,
    income_factor,
    apply_medical_exception,
    passes_income_check,
)

    
def test_large_family_increase_4children():
    assert(large_family_increase(4) == 6000.00) # εαν 4 παιδιά (υπολογίζουμε παιδια - 2) τα 2 τελευταία φαίρνουν την αύξηση, επομένως 3Κ * 2 = 6Κ
def test_large_family_increase_3children():
    assert(large_family_increase(3) == 3000.00) # 3 παιδια -> 1 * 3Κ = 3Κ
def test_large_family_increase_1child():
    assert(large_family_increase(1) == 0.0) # 1 παιδι -> δεν δικαιούται
def test_large_family_increase_2children():
    assert(large_family_increase(2) == 0.0) # 2 παιδια -> δεν δικαιούνται
def test_large_family_increase_not_child():
    with pytest.raises(ValueError):        # κανένα παιδί -> ValueError
        large_family_increase(0)
def test_large_family_increase_negative_child(): # αρνητική καταχώρηση παιδιών - > ValueError
    with pytest.raises(ValueError):
        large_family_increase(-1)
def test_large_family_increase_float_child():
    with pytest.raises(ValueError):       #δεκαδική καταχώριση παιδιών -> ValueError
        large_family_increase(1.3)
def test_large_family_increase_str_child():   # σε str η καταχώριση των παιδιων -> ValueError
    with pytest.raises(ValueError):
        large_family_increase("child")


def test_passes_income_check_false(): #ελεγχος εισοδηματικού κριτηρίου
    assert(passes_income_check(0.0) is False)   # εαν η τιμή είναι 0.0 τότε F
def test_passes_income_check_05():
    assert(passes_income_check(0.5) is True)  # εαν η τιμή είναι 0.5 τότε T
def test_passes_income_check_08():
    assert(passes_income_check(0.8) is True) # εαν η τιμή είναι 0.8 τότε T
def test_passes_income_check_1():
    assert(passes_income_check(1.0) is True) # εαν η τιμή είναι 1.0 τότε T
def test_passes_income_check_AnotherFloat():
    with pytest.raises(ValueError):           #εαν float -> ValueError
        passes_income_check(0.1)
def test_passes_income_check_negative():     # εαν ειναι αρνητικός -> ValueError
    with pytest.raises(ValueError):
        passes_income_check(-1)             
def test_passes_income_check_int():          # εαν είναι ακαίρεος -> ValueError
    with pytest.raises(ValueError):
        passes_income_check(5)
def test_passes_income_check_str():           # εαν ειναι str -> ValueError
    with pytest.raises(ValueError):
        passes_income_check("True")


def test_apply_medical_exception_0T():     # Eπιστρέφει το τελικό ποσοστό εισοδήματος, μετά την εξαίρεση για λόγους αναπηριας.
    assert(apply_medical_exception(0.0, True) == 0.5) # η μοναδική μετατροπή 0.0 -> 0.5 όταν True
def test_apply_medical_exception_0F():
    assert(apply_medical_exception(0.0, False) == 0.0)
def test_apply_medical_exception_05T():
    assert(apply_medical_exception(0.5, True) == 0.5)
def test_apply_medical_exception_05F():
    assert(apply_medical_exception(0.5, False) == 0.5)
def test_apply_medical_exception_08T():
    assert(apply_medical_exception(0.8, True) == 0.8)
def test_apply_medical_exception_08F():
    assert(apply_medical_exception(0.8, False) == 0.8)
def test_apply_medical_exception_1T():
    assert(apply_medical_exception(1.0, True) == 1.0)
def test_apply_medical_exception_1F():
    assert(apply_medical_exception(1.0, False) == 1.0)
def test_apply_medical_exception_float_factor_T():
    with pytest.raises(ValueError):
        apply_medical_exception(0.1, True) # άλλος δεκαδικός αριθμός απο τους επιτρεπόμενους + Τ -> ValueError
def test_apply_medical_exception_float_factor_F():
    with pytest.raises(ValueError):
        apply_medical_exception(0.1, False)     # άλλος δεκαδικός αριθμός απο τους επιτρεπόμενους + F -> ValueError
def test_apply_medical_exception_negative_factor_T():
    with pytest.raises(ValueError):
        apply_medical_exception(-1, True) # αρνητικός αριθμός + T -> ValueError
def test_apply_medical_exception_negative_factor_F():
    with pytest.raises(ValueError):
        apply_medical_exception(-1, False)  # αρνητικός αριθμός + F -> ValueError
def test_apply_medical_exception_int_factor_T():
    with pytest.raises(ValueError):
        apply_medical_exception(5, True) # ακεραιος αριθμός + T -> ValueError
def test_apply_medical_exception_int_factor_F():
    with pytest.raises(ValueError):
        apply_medical_exception(5, False)  # ακεραιος αριθμός + T -> ValueError
def test_apply_medical_exception_int_medical():
    with pytest.raises(ValueError):
        apply_medical_exception(0.5, 5) #έλεγχος το δεύτερο μέρος - ακεραιο
def test_apply_medical_exception_float_medical():
    with pytest.raises(ValueError):
        apply_medical_exception(0.8, 2.3) #έλεγχος το δεύτερο μέρος - δεκαδικό
def test_apply_medical_exception_str_medical():
    with pytest.raises(ValueError):
        apply_medical_exception(0.8, "medical") #έλεγχος το δεύτερο μέρος - str


# family_type, annual_income, limit_increase
# family type   -> "single" , "two_parents"
# annual_income -> "single"      -> 17K, 20K, 22K
# annual_income -> "two_parents" -> 25K, 30K, 33K
# limit_increase -> 0, 3000.00

#  επιτρεπτά σενάρια  -> income_factor
@pytest.mark.parametrize("family_type, annual_income, limit_increase, expected",[
    ("single", 17000.00, 0, 0.8),      #single , = 17000,  0, X 0.8
    ("single", 17000.01, 0, 0.8),      #single , =>17000, 0, X 0.8
    ("single", 16000.99, 3000.00, 1.0), #single , <17000, 0, X 1
    ("single", 22000.00, 6000.00, 1.0), #single , >= 22000, 6000, X 1.0
    ("single", 22000.00, 0, 0.0),       #single , >= 22000, 0, X 0.0
    ("single", 0.0, 0, 1.0),              #single , =0,  0, X 1

    ("two_parents", 33000.00, 0, 0.0),          #two_parents , >= 33000, 0, X 0.0
    ("two_parents", 33000.00, 2000.40, 0.5),    #two_parents , >= 33000, 2000, X 0.5
    ("two_parents", 32000.99, 1000.20, 0.5),    #two_parents , <33000, 1000, X 0.5
    ("two_parents", 30000.00, 0, 0.5),          #two_parents , >=30000, 0, X 0.5
    ("two_parents", 29000.99, 2000.20, 0.8),    #two_parents , <30000, 2000.24, X 0.8
    ("two_parents", 25000.00, 200, 1.0),        #two_parents , >=25000, 200, X 1.0
    ("two_parents", 24000.50, 2100.00, 1.0),    #two_parents , >=24000.50, 2100, X 1.0
    ("two_parents", 0.0, 2100, 1.0),              #two_parents , =0, 2100, X 1.0


])

def test_income_factor(family_type, annual_income, limit_increase, expected):
    assert(income_factor(family_type, annual_income, limit_increase) == expected)  


# μη επιτρεπτά σενάρια  -> income_factor
@pytest.mark.parametrize("family_type, annual_income, limit_increase", [ 
    ("family", 10000.00, 0),        #  family_type -> str
    (5, 22000.00, 3000),            #  family_type -> int
    (5.9, 28000.10, 0),             #  family_type -> float
    ("single", -1500.0, 0),        #  annual_income -> αρνητικό εισόδημα
    ("single", "income", 0),     #  annual_income -> str
    ("two_parents", 22000.45, -500),     #  limit_increase -> αρνητικό 
    ("two_parents", 23500.80, "1500"),   #  limit_increase -> str
    ("two_parents", 23500, 1500),   #  annual_income -> int
    ("two_parents", 0, 1500),       #  annual_income -> int 0 

])

def test_income_factor_invalid_input(family_type, annual_income, limit_increase):
    with pytest.raises(ValueError):
        income_factor(family_type, annual_income, limit_increase)



# age_factor
SUBMISSION_DATE = date(2026, 12, 1) # ai πως γινεται ο ελεγχος στις ημερομηνιες

@pytest.mark.parametrize("birth_date, is_student, disability_percent, expected", [
    (date(2016, 6, 1), False, 0, 1.0),     # birth_date -> 10 ετών + F -> 1.0
    (date(2016, 6, 1), True, 0, 1.0),      # birth_date -> 10 ετών + T -> 1.0
    (date(2026, 11, 15), False, 50, 0.0),  # birth_date -> κάτω από 1ος μηνών -> 0.0
    (date(2026, 11, 1), False, 50, 1.0),  # birth_date -> = 1ος μηνών -> 1.0
    (date(2026, 11, 15), True, 50, 0.0),  # birth_date -> κάτω από 1ος μηνών + >67-> 0.0(κάτω των 18 δεν μετράει αν is_student == True, ούτε αν >=67
    (date(2007, 10, 30), False, 0, 0.0),   # birth_date -> 19 ετών + F + <67 -> 0.0
    (date(2007, 11, 15), False, 67, 0.5),  # birth_date -> 19 ετών + F + =67 -> 0.5
    (date(2007, 11, 15), False, 70, 0.5),  # birth_date -> 19 ετών + F + >67 -> 0.5
    (date(2007, 11, 15), False, 100, 0.5), # birth_date -> 19 ετών + F + <=100 -> 0.5
    (date(2007, 11, 15), True, 68, 0.5),   # birth_date -> 19 ετών + T + >=67 -> 0.5
    (date(2007, 11, 15), False, 66, 0.0),  # birth_date -> 19 ετών + F + <67 -> 0.0
    (date(2006, 11, 15), True, 0, 0.5),    # birth_date -> 20 ετών + T + <67 -> 0.5
    (date(2002, 11, 30), False, 50, 0.0),  # birth_date -> <26 ετών + F + <67 -> 0.0
    (date(2000, 11, 30), False, 50, 0.0),  # birth_date -> =26 ετών + F + <67 -> 0.0
    (date(2000, 12, 2), True, 50, 0.5),    # birth_date -> <26 ετών + T + <67 -> 0.5
    (date(2000, 12, 1), True, 50, 0.0),    # birth_date -> =26 ετών + T + <67 -> 0.0
    (date(2000, 12, 1), True, 80, 0.0),    # birth_date -> =26 ετών + T + >67 -> 0.0
    (date(2008, 12, 1), False, 50, 0.0),   # birth_date -> >=18 ετών + F + <67 -> 0.0
    (date(2008, 12, 1), True, 50, 0.5),   # birth_date -> =18 ετών + T + <67 -> 0.5
    (date(2008, 12, 2), False, 50, 1.0),   # birth_date -> <18 ετών + F + <67 -> 1.0 
])

def test_age_factor(birth_date, is_student, disability_percent, expected):
    assert age_factor(birth_date, is_student, disability_percent, SUBMISSION_DATE) == expected

@pytest.mark.parametrize("birth_date, is_student, disability_percent, submission_date", [
    ("01-06-2016", False, 0, SUBMISSION_DATE),          # birth_date -> str
    (date(2036, 12, 1), False, 0, SUBMISSION_DATE),     # birth_date -> μεταγενεστερη
    (date(2008, 9, 1), "False", 0, SUBMISSION_DATE),   # is_student -> str
    (date(2008, 10, 1), 8, 0, SUBMISSION_DATE),         # is_student -> int
    (date(2008, 12, 1), 8.9, 0, SUBMISSION_DATE),       # is_student -> float
    (date(2016, 12, 1), False, "60", SUBMISSION_DATE),  # disability_percent -> str
    (date(2006, 12, 1), False, -60, SUBMISSION_DATE),   # disability_percent -> negative
    (date(2000, 12, 1), False, 55.0, SUBMISSION_DATE),  # disability_percent -> float
    (date(2000, 12, 1), False, 101, SUBMISSION_DATE),  # disability_percent -> >100
    (date(2016, 6, 1), False, 0, "01-12-2026"),        # submission_date -> str
])
def test_age_factor_invalid_input(birth_date, is_student, disability_percent, submission_date):
    with pytest.raises(ValueError):
        age_factor(birth_date, is_student, disability_percent, submission_date)

