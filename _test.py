import pytest

# fun to test square
def square(n):
    return n**2
def cube(n):
    return n**3
def fifthpwr(n):
    return n**5
# testing functions
def test_square():
    assert square(2)== 4,"Test failed"
    assert square(3)== 9,"Test failed"
def test_cube():
    assert cube(2)== 8,"Test failed"
    assert cube(3)== 27,"Test failed"
def test_fifthpower():
    assert fifthpwr(2)== 32,"Test failed"
    assert fifthpwr(3)== 243,"Test failed"

# test for invalid input
def test_invalid_input():
    with pytest.raises(TypeError):
        square("string")
