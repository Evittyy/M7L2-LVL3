import pytest
from calculate.calculator_program import calculate

def test_calculate_addition():
    assert calculate(1, 1, '+') == 2

def test_calculate_subtraction():
    assert calculate(5, 3, '-') == 2

def test_calculate_multiplication():
    assert calculate(4, 3, '*') == 12

def test_calculate_division():
    assert calculate(8, 2, '/') == 4

def test_calculate_unknown_operation():
    assert calculate(5, 5, 'tidak diketahui') == "Operasi tidak diketahui."

# Tes tambahan opsional
def test_calculate_division_by_zero():
    assert calculate(5, 0, '/') == "Tidak dapat dibagi dengan nol."

def test_calculate_negative_numbers():
    assert calculate(-3, -2, '+') == -5

def test_calculate_float_result():
    assert calculate(7, 2, '/') == 3.5
