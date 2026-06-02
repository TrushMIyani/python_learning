import getpass
import os

import snowflake.connector


def snowflake_connection():
    snowflake_user = os.getenv("SNOWFLAKE_USER") or input("Enter Snowflake username: ")
    snowflake_password = os.getenv("SNOWFLAKE_PASSWORD") or getpass.getpass("Enter Snowflake password: ")

    conn = snowflake.connector.connect(
        connection_name="my_example_connection",
        user=snowflake_user,
        password=snowflake_password
    )

    return conn
