from calculator import add, subtract

def test_subtract():
    assert subtract(10, 5) == 5

def test_subtract_negative():
    assert subtract(-2, -3) == 1

def test_subtract_zero():
    assert subtract(5, 0) == 5