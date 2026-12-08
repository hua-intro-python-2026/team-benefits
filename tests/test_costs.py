from app.costs import base_amount, disability_bonus, parent_disability_increase

# base_amount

def test_base_amount_first_child():
    assert base_amount(1) == 250.00

def test_base_amount_second_child():
    assert base_amount(2) == 150.00

def test_base_amount_third_and_next_child():
    assert base_amount(3) == 50.00
    assert base_amount(5) == 50.00

def test_base_amount_zero_or_negative():
    for value in [0, -1]:
        try:
            base_amount(value)
            assert False, f"Έπρεπε να βγει ValueError για {value}"
        except ValueError:
            pass

def test_base_amount_not_integer():
    for value in [1.5, "1", True]:
        try:
            base_amount(value)
            assert False, f"Έπρεπε να βγει ValueError για {value}"
        except ValueError:
            pass

# disability_bonus (UC 11)

def test_disability_bonus_below_50():
    # κάτω από 50% -> x1.0
    assert disability_bonus(100, 0) == 100.00
    assert disability_bonus(100, 49) == 100.00

def test_disability_bonus_50_to_66():
    # από 50% έως κάτω από 67% -> x1.1
    assert disability_bonus(100, 50) == 110.00
    assert disability_bonus(100, 66) == 110.00

def test_disability_bonus_67_to_100():
    # από 67% έως 100% -> x1.2
    assert disability_bonus(100, 67) == 120.00
    assert disability_bonus(100, 100) == 120.00

def test_disability_bonus_rounds_to_two_decimals():
    assert disability_bonus(33.33, 50) == 36.66   # 36.663 -> 36.66

def test_disability_bonus_invalid_amount():
    for value in [0, -100, True]:
        try:
            disability_bonus(value, 50)
            assert False, f"Έπρεπε να βγει ValueError για ποσό {value}"
        except ValueError:
            pass

def test_disability_bonus_invalid_percent():
    for value in [101, 50.5]:
        try:
            disability_bonus(100, value)
            assert False, f"Έπρεπε να βγει ValueError για ποσοστό {value}"
        except ValueError:
            pass

# parent_disability_increase

def test_parent_disability_below_67():
    assert parent_disability_increase(0) == 0.0
    assert parent_disability_increase(66) == 0.0

def test_parent_disability_67_and_above():
    assert parent_disability_increase(67) == 4000.00
    assert parent_disability_increase(100) == 4000.00

def test_parent_disability_invalid():
    for value in [-1, 101, 67.0, True]:
        try:
            parent_disability_increase(value)
            assert False, f"Έπρεπε να βγει ValueError για {value}"
        except ValueError:
            pass