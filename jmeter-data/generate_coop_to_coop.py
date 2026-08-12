import csv

input_file = "activated_cooperative_data.csv"
output_file = "coop_to_coop_transfer_kyc.csv"

cooperatives = []

with open(input_file, newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        cooperatives.append(row)

total = len(cooperatives)
half = total // 2

with open(output_file, "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "sender_cooperative_id",
        "sender_cooperative_name",
        "receiver_cooperative_id",
        "receiver_cooperative_name"
    ])

    # First half → Second half
    for i in range(half):

        writer.writerow([
            cooperatives[i]["cooperative_id"],
            cooperatives[i]["cooperative_name"],
            cooperatives[i + half]["cooperative_id"],
            cooperatives[i + half]["cooperative_name"]
        ])

    # Second half → First half
    for i in range(half):

        writer.writerow([
            cooperatives[i + half]["cooperative_id"],
            cooperatives[i + half]["cooperative_name"],
            cooperatives[i]["cooperative_id"],
            cooperatives[i]["cooperative_name"]
        ])

print(f"{output_file} created successfully")