import pandas as pd

from calibration import calibrate_dc
from chips import make_chips
from measurements import run_tests, check


def verdict(results):
    for name, value in results.items():
        if check(name, value) == "FAIL":
            return "FAIL"
    return "PASS"


rows = []

for number, fault, chip in make_chips():
    before = run_tests(chip)
    calibrate_dc(chip)
    after = run_tests(chip)

    row = {"Chip": number}
    row.update(before)
    row["Result"] = verdict(before)
    row["DC after, mV"] = after["DC offset, mV"]
    row["Result after"] = verdict(after)
    row["Real fault"] = fault
    rows.append(row)

table = pd.DataFrame(rows).round(2)
print(table.to_string(index=False))
print()
print("Passed before calibration:", (table["Result"] == "PASS").sum(), "of", len(table))
print("Passed after calibration: ", (table["Result after"] == "PASS").sum(), "of", len(table))

table.to_csv("results.csv", index=False)
print("Saved: results.csv")