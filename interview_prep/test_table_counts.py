import pytest

from read_parameter import load_parameter


TEST_CONFIG = load_parameter()
TABLE_NAMES = TEST_CONFIG["tables"]


@pytest.mark.parametrize("table_name", TABLE_NAMES, indirect=True)
def test_table_row_count(data):


    assert len(df) >= 0
