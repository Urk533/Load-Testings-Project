import csv
import os

print("Current Directory:", os.getcwd())

first_names = [
    "Supriya", "Anita", "Sita", "Hari", "Ramesh",
    "Kiran", "Sabina", "Bina", "Prakash", "Ram",
    "Bishal", "Suman", "Aashish", "Roshan", "Sanjay",
    "Maya", "Gita", "Nirmala", "Pooja", "Sarita"
]

last_names = [
    "Khadka", "Sharma", "Thapa", "Gurung", "Karki",
    "Rai", "Lama", "Shrestha", "Tamang", "Bhandari",
    "Acharya", "Koirala", "Poudel", "Adhikari", "Basnet",
    "Maharjan", "Yadav", "Chaudhary", "Joshi", "KC"
]

with open("members_kyc.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "cooperative_id",
        "cooperative_name",
        "name",
        "email",
        "account_number",
        "dob",
        "citizenship_number",
        "issued_date",
        "issued_district"
    ])

    for i in range(570, 582):

        first_name = first_names[(i - 1) % len(first_names)]
        last_name = last_names[((i - 1) // len(first_names)) % len(last_names)]

        writer.writerow([
            "137820d4-424a-4a85-9d41-86f7bdda2a13",
            "NIFN Load Test Cooperative 300126",

            f"{first_name} {last_name}",

            f"member{i}@gmail.com",

            f"ACC{10000000 + i}",

            "1990-01-01",

            f"12-34-56-{10000 + i}",

            "2010-05-15",

            "Kathmandu"
        ])

print("members_kyc.csv created successfully")