import pytest

@pytest.fixture(scope="function")
def num():
    x=1
    y=3
    return x,y



#@pytest.mark.parametrize(num)
def test_1st(num):
    num1,num2 = num
    assert num1 == num2, f"Expected num:{num1} not matching with actual num:{num2}"

