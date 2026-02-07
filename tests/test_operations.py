from numbers import Number
import pytest
from app.operations import Operations

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (-1, 1, 0),
    (0, 0, 0),
    (2.5, 3.5, 6.0),     
    (-2.5, 3.5, 1.0),  
],
    ids=[
        "add_positive_integers",
        "add_negative_integer_with_positive_integer",
        "add_two_zero",
        "add_two_positive_floats",
        "add_negative_float_with_positive_float",
    ])

def test_add(a: Number, b: Number, expected: float) -> None:
    assert Operations.addition(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (5, 3, 2),  
    (-5, -3, -2),  
    (0, 0, 0),   
    (10.5, 5.5, 5.0),  
    (-10.5, -5.5, -5.0), 
],
    ids=[
        "subtract_positive_integers",
        "subtract_negative number_with_negative_integer",
        "subtract_zeros",
        "subtract_two_positive_floats",
        "subtract_two_negative_floats",
    ])
def test_subtract(a: Number, b: Number, expected: float) -> None:
    assert Operations.subtraction(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 6), 
    (0, 10, 0),   
    (-2, -3, 6),       
    (2.5, 4.0, 10.0),    
    (-2.5, 4.0, -10.0),
],
    ids=[
        "multiply_positive_integers",
        "multiply_zero_with_positive_integer",
        "multiply_two_negative_integers",
        "multiply_two_positive_floats",
        "multiply_negative_float_with_positive_float",
    ])
def test_multiply (a: Number, b: Number, expected: float) -> None:
    assert Operations.multiplication(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (6, 3, 2),   
    (-6, -3, 2),   
    (6.0, 3.0, 2.0), 
    (-6.0, 3.0, -2.0),  
    (0, 5, 0.0),
],
    ids=[
        "divide_positive_integers",
        "divide_two_negative_integers",
        "divide_two_positive_floats",
        "divide_negative_float_with_positive_float",
        "divide_zero_by_positive_integer",
    ])
def test_divide(a: Number, b: Number, expected: float) -> None:
    assert Operations.division(a, b) == expected

@pytest.mark.parametrize("a,b", [
    (1,0), 
    (-1,0), 
    (0,0),
],
    ids=[
        "divide_positive_dividend_by_zero",
        "divide_negative_dividend_by_zero",
        "divide_zero_by_zero",
    ])
def test_division_by_zero(a: Number, b: Number) -> None:
    with pytest.raises(ValueError) as excinfo:
        Operations.division(a, b)
    assert str(excinfo.value) == "Cannot divide by zero."