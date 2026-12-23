from calculator import add

def test_add():
    assert add(5, 3) == 8

def test_add_negative():
    assert add(-2, -3) == -5

def test_add_zero():
    assert add(5, 0) == 5

def test_add_positive_negative():
    assert add(10, -5) == 5