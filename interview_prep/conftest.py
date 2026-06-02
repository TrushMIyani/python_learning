import pytest

from data_loader import DataLoader
from read_parameter import load_parameter
from snowflake_connector import snowflake_connection





@pytest.fixture(scope="session")
def snowflake_conn():
    conn = snowflake_connection()
    yield conn
    conn.close()


@pytest.fixture(scope="function")
def table_name(request):
    return request.param


@pytest.fixture(scope="function")
def data(snowflake_conn, table_name):
    return DataLoader.load_table_data(snowflake_conn, table_name)
