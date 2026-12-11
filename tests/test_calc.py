import pytest
from src.calc import add, multiply

def test_add_positive_numbers():
    assert add(2, 3) == 5

def test_multiply_numbers():
    assert multiply(4, 5) == 20

def test_add_invalid_type():
    with pytest.raises(TypeError):
        add("2", 3)