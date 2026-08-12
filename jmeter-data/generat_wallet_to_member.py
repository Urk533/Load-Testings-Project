import csv

input_file = "loaded_user_wallet_data.csv"
output_file = "wallet_to_member_transfer_kyc.csv"

rows = []

with open(input_file, newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        rows.append(row)

with open(output_file, "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "sender_user_id",
        "sender_user_name",
        "receiver_member_id",
        "receiver_member_name",
        "receiver_member_cooperative_id",
        "receiver_member_cooperative_name",
        "receiver_member_account_number"
    ])

    for row in rows:

        writer.writerow([
            row["user_id"],
            row["user_name"],
            row["member_id"],
            row["member_name"],
            row["cooperative_id"],
            row["cooperative_name"],
            row["account_number"]
        ])

print("wallet_to_member_transfer_kyc.csv created successfully")