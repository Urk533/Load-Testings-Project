import csv

wallet_file = "enrolled_wallet_user_data.csv"
member_file = "activated_member_data.csv"
output_file = "link_account_kyc.csv"

wallet_users = []
members = []

with open(wallet_file, newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        wallet_users.append(row)

with open(member_file, newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        members.append(row)

count = min(len(wallet_users), len(members))

with open(output_file, "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "user_id",
        "user_name",
        "member_id",
        "cooperative_name",
        "cooperative_id",
        "member_name",
        "account_number"
    ])

    for i in range(count):

        writer.writerow([
            wallet_users[i]["user_id"],
            wallet_users[i]["full_name"],
            members[i]["member_id"],
            members[i]["cooperative_name"],
            members[i]["cooperative_id"],
            members[i]["name"],
            members[i]["account_number"]
        ])

print(f"{output_file} created successfully")