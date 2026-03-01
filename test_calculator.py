"""
Unit Tests for Lumen Calculator 💡
"""
import pytest
from calculator import add, subtract, multiply, divide, power, modulo

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5
    assert subtract(-3, -3) == 0

def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10
    assert multiply(0, 100) == 0

def test_divide():
    assert divide(10, 2) == 5
    assert divide(7, 2) == 3.5
    with pytest.raises(ValueError):
        divide(5, 0)

def test_power():
    assert power(2, 10) == 1024
    assert power(5, 0) == 1
    assert power(3, 3) == 27

def test_modulo():
    assert modulo(10, 3) == 1
    assert modulo(15, 5) == 0
    with pytest.raises(ValueError):
        modulo(5, 0)

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
