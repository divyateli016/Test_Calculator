import pytest
from calculator import Calculator

calc = Calculator()#creating the object

def test_add():
    assert calc.fun_add(2,3)==5

def test_sub():
    assert calc.fun_sub(10,4) == 6

def test_multiply():
    assert calc.fun_multiply(4,10)==40

def test_division():
    assert calc.fun_divide(10,2)==5

def test_divide_by_zero():
    with pytest.raises(ValueError):
        calc.fun_divide(5,0)

