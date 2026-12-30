"""Activity: change TARGET and switch from bar to barh. Run in Python 3."""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
TARGET = 60
df = pd.DataFrame({"Subject": ["English", "Hindi", "Maths", "Science", "Computer"], "Average": [72, 78, 48, 62, 85]})
colors = ["#C35348" if value < TARGET else "#087D78" for value in df["Average"]]
fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(df["Subject"], df["Average"], color=colors)
ax.axhline(TARGET, color="#132B46", linestyle="--", label=f"Target {TARGET}%")
ax.set(ylim=(0, 100), ylabel="Average marks (%)", title="Subject average (fictional practice data)")
ax.legend()
fig.tight_layout()
output = Path(__file__).with_name("subject_chart.png")
fig.savefig(output, dpi=160)
print("Saved", output)
plt.show()
