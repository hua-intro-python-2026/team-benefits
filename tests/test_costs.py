import pytest
from app.costs import base_amount, disability_bonus, parent_disability_increase

# base_amount

def test_base_amount_first_child():
    assert base_amount(1) == 250.00

def test_base_amount_second_child():
    assert base_amount(2) == 150.00

def test_base_amount_third_and_next_child():
    assert base_amount(3) == 50.00
    assert base_amount(5) == 50.00

@pytest.mark.parametrize("value", [0, -1, 1.5, "1", True])
def test_base_amount_invalid(value):
    with pytest.raises(ValueError):
        base_amount(value)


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

def test_disability_bonus_rounds_half_up():
    assert disability_bonus(1.15, 50) == 1.27   # 1.265 -> 1.27

@pytest.mark.parametrize("value", [0, -100, "100", True])
def test_disability_bonus_invalid_amount(value):
    with pytest.raises(ValueError):
        disability_bonus(value, 50)

@pytest.mark.parametrize("value", [-1, 101, 50.5, "50", True])
def test_disability_bonus_invalid_percent(value):
    with pytest.raises(ValueError):
        disability_bonus(100, value)

# parent_disability_increase

def test_parent_disability_below_67():
    assert parent_disability_increase(0) == 0.0
    assert parent_disability_increase(66) == 0.0

def test_parent_disability_67_and_above():
    assert parent_disability_increase(67) == 4000.00
    assert parent_disability_increase(100) == 4000.00

@pytest.mark.parametrize("value", [-1, 101, 67.0, True]) # Δεχόμαστε μόνο int, οπότε και το 67.0 (float) θεωρείται λάθος
def test_parent_disability_invalid(value):
    with pytest.raises(ValueError):
        parent_disability_increase(value)
