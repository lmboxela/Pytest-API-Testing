import pytest

@pytest.mark.parametrize('test_input', [80, 91, 310, 15])
def test_parm01(test_input):
    assert test_input > 50