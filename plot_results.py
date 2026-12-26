import matplotlib.pyplot as plt
import pandas as pd

table = pd.read_csv("results.csv")

plt.figure(figsize=(9, 4.5))
plt.axhspan(-10, 10, color="lightgreen", alpha=0.4, label="Allowed range")
plt.scatter(table["Chip"], table["DC offset, mV"], color="tab:red", marker="x", s=60, label="Before calibration")
plt.scatter(table["Chip"], table["DC after, mV"], color="tab:blue", label="After calibration")
plt.title("DC offset of 20 simulated receivers")
plt.xlabel("Chip number")
plt.ylabel("DC offset, mV")
plt.xticks(table["Chip"])
plt.legend()
plt.tight_layout()
plt.savefig("calibration.png", dpi=150)
print("Saved: calibration.png")