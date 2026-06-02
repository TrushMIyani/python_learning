import csv
import json

# --- CSV ---
# Reading
with open("employees_src_Org.csv", "r") as f:
    reader = csv.DictReader(f)
    rows = list(reader)  # list of dicts, keys = column headers
    print(rows)