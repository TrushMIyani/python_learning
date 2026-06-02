from read_parameter import load_parameter
import pytest

file_content = load_parameter()
table_names=file_content["tables"]
#print (table_name)

@pytest.mark.parametrize("table_names_list",table_names)
def test_sample1(table_names_list):
    assert table_names_list=="order"

def test_sample2():
    assert 1 == 2

def test_sample3():
    assert 1 == 1
