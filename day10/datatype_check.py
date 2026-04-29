import pandas as pd
from decimal import Decimal

# Sample DataFrames
df_snowflake = pd.DataFrame({'amount': [Decimal('100.00'), Decimal('200.00')]})
df_oracle     = pd.DataFrame({'amount': [100, 200]})

# Normalize: cast both to float64 (or Int64 for whole numbers)
df_snowflake['amount'] = pd.to_numeric(df_snowflake['amount'], errors='coerce')
df_oracle['amount']    = pd.to_numeric(df_oracle['amount'],    errors='coerce')

# Now compare safely
df_snowflake.equals(df_oracle)