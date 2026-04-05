"""
Program: test_rotation_utils.py
Author: Dashawn Duncan
Date: 4/5/2026
Purpose: A test module for the rotation_utils.py utility.
Starter Code: Logic based on rotation_utils.py assignment instructions.
"""

import pytest
from rotation_utils import adjust_rotation


def test_positive_within_range():
    assert adjust_rotation(100) == 100

def test_positive_one_overflow():
    assert adjust_rotation(460) == 100

def test_positive_multi_overflow():
    assert adjust_rotation(820) == 100

def test_negative_within_range():
    
    assert adjust_rotation(-100) == 260

def test_negative_one_overflow():
    
    assert adjust_rotation(-460) == 260

def test_negative_multi_overflow():
    
    assert adjust_rotation(-820) == 260

def test_non_numeric_input():
    
    with pytest.raises(TypeError):
        adjust_rotation("abc")


def test_zero_rotation():
    assert adjust_rotation(0) == 0

def test_full_rotation_boundaries():
    assert adjust_rotation(360) == 0
    assert adjust_rotation(720) == 0

def test_floating_point_input():
    
    assert adjust_rotation(100.5) == 100.5
    assert adjust_rotation(-45.5) == 314.5

