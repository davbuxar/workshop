"""Use the same 50 fictional students as the Excel dashboard."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
root = Path(__file__).resolve().parent
df = pd.read_csv(root / "records.csv", dtype={"Student_ID": str})
subjects = ["English", "Hindi", "Maths", "Science", "Computer"]
df[subjects] = df[subjects].apply(pd.to_numeric, errors="coerce")
df[subjects] = df[subjects].where(df[subjects].ge(0) & df[subjects].le(100))
complete = df[subjects].notna().all(axis=1)
results = df.loc[complete, subjects]
print("Records:", len(df), "Completed:", complete.sum(), "Pending:", (~complete).sum())
if len(results):
    print("Pass %:", round(100 * results.ge(33).all(axis=1).mean(), 1))
    print("Overall mean:", round(results.mean(axis=1).mean(), 1))
class_means = df.groupby("Class", sort=False)[subjects].mean()
print(class_means.round(1))
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
df[subjects].mean().plot.bar(ax=axes[0], color="#087D78", ylim=(0, 100), title="Subject averages (%)", rot=25)
im = axes[1].imshow(class_means, cmap="RdYlGn", vmin=0, vmax=100)
axes[1].set_xticks(range(len(subjects)), subjects, rotation=30, ha="right")
axes[1].set_yticks(range(len(class_means)), class_means.index)
axes[1].set_title("Class-wise heat map (%)")
for i, row in enumerate(class_means.to_numpy()):
    for j, v in enumerate(row):
        if pd.notna(v): axes[1].text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=9)
fig.colorbar(im, ax=axes[1], fraction=.05)
fig.tight_layout()
fig.savefig(root / "dashboard_chart.png", dpi=160)
plt.show()
