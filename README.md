# NIFN Middleware Load Tests

JMeter test plan (`FIrst Test.jmx`) for load testing `middleware.nifn.org.np`.
All file paths in the plan are relative to the repo, so it runs from any checkout location.

## Requirements

- Apache JMeter 5.6+
- **Custom Thread Groups plugin** (`jpgc-casutg`) — the plan contains an Ultimate Thread Group
  and will not load without it. Install via JMeter Plugins Manager, or drop
  `jmeter-plugins-casutg-*.jar` + `jmeter-plugins-manager-*.jar` into `lib/ext/`
  and `jmeter-plugins-cmn-jmeter-*.jar` into `lib/`.
- Python 3 (for the data generators)

## Data pipeline

Seed generators (fake KYC data, run before a fresh cycle):

```bash
cd jmeter-data
python3 generate_coops.py          # -> cooperatives_kyc.csv
python3 generate_members.py        # -> members_kyc.csv
python3 generate_wallet_users.py   # -> wallet_users_kyc.csv
```

> Enroll endpoints reject duplicates. For a fresh batch, bump the `range(...)`
> in the seed scripts first — re-running with the same range re-submits
> already-enrolled registration numbers.

During a run, the plan's Groovy post-processors write runtime CSVs
(`enrolled_*`, `activated_*`, `loaded_*`, `linked_*`, `finalized_*`) into `jmeter-data/`.
The chained generators turn those into inputs for the link/transfer groups:

```bash
cd jmeter-data
python3 generate_balancesheet.py       # activated_cooperative_data.csv -> cooperative_balancesheet.csv
python3 generat_link_account_coop.py   # -> link_account_kyc.csv
python3 generate_wallet_to_wallet.py   # -> wallet_to_wallet_transfer_kyc.csv
python3 generat_wallet_to_member.py    # -> wallet_to_member_transfer_kyc.csv
python3 generate_coop_to_coop.py       # -> coop_to_coop_transfer_kyc.csv
```

So a full end-to-end cycle is: seed generators → JMeter pass 1 (enroll/activate/load
groups) → chained generators → JMeter pass 2 (link/transfer/balance-inquiry groups).

## Running

Always run headless — GUI mode cannot drive 1000 threads and fakes errors:

```bash
jmeter -n -t "FIrst Test.jmx" -l results.jtl -e -o report
```

The `report` folder must not exist beforehand. Open `report/index.html` afterwards;
the Errors page breaks failures down by response code. Thread groups run
consecutively (Test Plan option), so errors can be attributed to a group by time.

All samplers have connect timeout 5 s / response timeout 60 s.

## Expected errors

- Duplicate-rejection errors on enroll groups when CSV rows recycle (loop 2) or
  when the seed range was already enrolled.
- `Balance Inquiry (Multiple Value)` fails until `cooperative_balancesheet.csv`
  is built from a prior run (`generate_balancesheet.py`).
