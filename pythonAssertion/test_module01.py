import pytest

@pytest.mark.smoke
def test_a1():
    assert 'Lwazi' == "Lwazi"

def test_a2():
    assert 3*2 == 6

def test_a3():
    assert 2/1 == 8