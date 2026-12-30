import pandas as pds
from faker import Faker

fake = Faker()

print(fake.name())
print(fake.address())
print(fake.text())
print(fake.email())

# Localization
fake_de = Faker('de_DE')
print(fake_de.name())

fake_fr = Faker('fr_FR')
print(fake_fr.name())

fake_in = Faker('en_IN')
print(fake_in.name())

fake_arabic = Faker('ar_EG')
print(fake_arabic.name())

users = []
for i in range(1, 101):
    users.append({
        "id": i,
        "name": fake.name(),
        "email": fake.unique.email(),  # .unique prevents duplicates
        "phone": fake.phone_number(),
        "company": fake.company(),
        "created_at": fake.date_this_year().isoformat()
    })

df = pd.DataFrame(users)
df.to_excel("fake_users.xlsx", index=False, sheet_name="Users")

print("Saved to fake_users.xlsx")


