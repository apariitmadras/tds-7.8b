import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from pathlib import Path

# Quarterly retention data (2024)
data = {
    "Quarter": ["Q1", "Q2", "Q3", "Q4"],
    "RetentionRate": [71.51, 74.36, 71.96, 71.98],  # %
}
df = pd.DataFrame(data)

# Compute and print average (must be 72.45)
avg = round(df["RetentionRate"].mean(), 2)
print(f"Average retention (2024): {avg:.2f}")  # -> 72.45

# Plot: trend + industry benchmark (85)
plt.figure(figsize=(8, 5))
plt.plot(df["Quarter"], df["RetentionRate"], marker="o", linewidth=2, label="Company Retention")
plt.axhline(85, linestyle="--", linewidth=1.5, color="red", label="Industry Target (85)")
plt.title("Customer Retention Rate — 2024 (Quarterly)")
plt.xlabel("Quarter")
plt.ylabel("Retention Rate")
plt.ylim(0, 100)
plt.gca().yaxis.set_major_formatter(PercentFormatter(100))
for x, y in zip(df["Quarter"], df["RetentionRate"]):
    plt.text(x, y + 0.6, f"{y:.2f}%", ha="center", va="bottom", fontsize=9)
plt.grid(True, alpha=0.3)
plt.legend(frameon=True)
plt.tight_layout()

# Save the chart in the repo root
out_path = Path(__file__).resolve().parents[1] / "retention_trend.png"
plt.savefig(out_path, dpi=150)
