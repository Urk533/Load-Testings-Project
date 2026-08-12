import csv

with open("cooperatives_kyc.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "cooperative_name",
        "registration_number",
        "pan_number",
        "registration_authority",
        "registration_date",
        "cooperative_type",
        "cooperative_code",
        "cooperative_email",
        "password"
    ])

    for i in range(70307, 70609):

        writer.writerow([
            f"NIFN Load Test Cooperative {i:04}",      # cooperative_name

            f"ACC{i:08}",                             # registration_number

            f"{200000000 + i}",                       # 9 digit pan number

            "Department of Cooperatives",             # registration_authority

            "2026-08-04",                             # registration_date

            "SAVING",                                 # cooperative_type

            f"COOP{i:04}",                            # cooperative_code

            f"coop{i:04}@nifn.com",                  # cooperative_email

            "SecureP@ss123"                           # password
        ])