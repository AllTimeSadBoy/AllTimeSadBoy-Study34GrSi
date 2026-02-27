import pytest
from app.calc import divide, is_even

def test_divide_ok():
    assert divide(10, 2) == 5

def test_is_even_ok():
    assert is_even(4) is True
    assert is_even(5) is False

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
