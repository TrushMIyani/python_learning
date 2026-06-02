from faker import Faker
import pandas as pd

fake = Faker()

# Create a list of 5 fake user profiles
data = []
for _ in range(5):
    data.append({
        "user_id": fake.uuid4(),
        "name": fake.name(),
        "email": fake.email(),
        "address": fake.address().replace("\n", ", "),
        "signup_date": fake.date_this_decade()
    })

df = pd.DataFrame(data)
print(df["signup_date"])