import csv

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

with open("wallet_users_kyc.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "full_name",
        "phone_number",
        "email",
        "password",
        "transaction_pin"
    ])

    # Creates users 
    for i in range(140, 152):

        first_name = first_names[(i - 1) % len(first_names)]
        last_name = last_names[((i - 1) // len(first_names)) % len(last_names)]

        writer.writerow([
            f"{first_name} {last_name}",
            f"9841{i:06}",
            f"walletuser{i}@gmail.com",
            f"WalletUser@{i}",
            f"{1000 + i:04d}"
        ])

print("wallet_users.csv created successfully")