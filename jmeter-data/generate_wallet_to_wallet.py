# import csv

# input_file = "loaded_user_wallet_data.csv"
# output_file = "wallet_to_wallet_transfer_kyc.csv"

# users = []

# with open(input_file, newline="") as f:
#     reader = csv.DictReader(f)

#     for row in reader:
#         users.append(row)

# with open(output_file, "w", newline="") as f:

#     writer = csv.writer(f)

#     writer.writerow([
#         "sender_user_id",
#         "sender_user_name",
#         "receiver_user_id",
#         "receiver_user_name"
#     ])

#     # First half → Second half
#     for i in range(5):

#         writer.writerow([
#             users[i]["user_id"],
#             users[i]["user_name"],
#             users[i + 5]["user_id"],
#             users[i + 5]["user_name"]
#         ])

#     # Second half → First half
#     for i in range(5):

#         writer.writerow([
#             users[i + 5]["user_id"],
#             users[i + 5]["user_name"],
#             users[i]["user_id"],
#             users[i]["user_name"]
#         ])

# print("wallet_to_wallet_transfer.csv created successfully")

import csv

input_file = "loaded_user_wallet_data.csv"
output_file = "wallet_to_wallet_transfer_kyc.csv"

users = []

with open(input_file, newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        users.append(row)

total = len(users)
half = total // 2

with open(output_file, "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "sender_user_id",
        "sender_user_name",
        "receiver_user_id",
        "receiver_user_name"
    ])

    for i in range(half):

        writer.writerow([
            users[i]["user_id"],
            users[i]["user_name"],
            users[i + half]["user_id"],
            users[i + half]["user_name"]
        ])

    for i in range(half):

        writer.writerow([
            users[i + half]["user_id"],
            users[i + half]["user_name"],
            users[i]["user_id"],
            users[i]["user_name"]
        ])

print(f"{output_file} created successfully")