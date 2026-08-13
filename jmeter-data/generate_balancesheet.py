import csv

input_file = "activated_cooperative_data.csv"
output_file = "cooperative_balancesheet.csv"

cooperatives = []

with open(input_file, newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        cooperatives.append(row)

with open(output_file, "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow(["coop_id"])

    for row in cooperatives:
        writer.writerow([row["cooperative_id"]])

print(f"{output_file} created successfully with {len(cooperatives)} rows")
