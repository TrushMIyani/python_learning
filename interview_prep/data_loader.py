import pandas as pd


class DataLoader:
    @staticmethod
    def load_table_as_dataframe(conn, table_name):
        query = f"SELECT * FROM {table_name}"
        df = pd.read_sql(query, conn)
        return df

    @staticmethod
    def load_table_data(conn, table_name):
        df = DataLoader.load_table_as_dataframe(conn, table_name)
        return {
            "table_name": table_name,
            "df": df,
            "row_count": len(df),
        }
