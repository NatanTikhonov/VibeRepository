import numpy as np
import matplotlib.pyplot as plt

# Те же данные: 5 предметов × 4 группы
subjects = ["Математика", "Физика", "Химия", "История", "Биология"]
groups = ["Группа A", "Группа B", "Группа C", "Группа D"]
data = np.array([
    [32, 21, 18, 15, 14],
    [28, 25, 20, 17, 10],
    [35, 18, 22, 13, 12],
    [30, 23, 19, 16, 12],
])
colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52"]
x = np.arange(len(subjects))
n = len(groups)

fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# (1) Stacked: сегменты друг на друге
ax = axes[0]
bottom = np.zeros(len(subjects))
for i in range(n):
    ax.bar(x, data[i], bottom=bottom, color=colors[i], edgecolor="white",
           width=0.6, label=groups[i])
    bottom += data[i]
ax.set_title("Stacked (абсолютные значения)")
ax.set_ylabel("Количество студентов")

# (2) Grouped: столбцы рядом, смещение x + (i - n/2) * width
ax = axes[1]
width = 0.2
for i in range(n):
    ax.bar(x + (i - n / 2) * width, data[i], width=width, align="edge",
           color=colors[i], edgecolor="white", label=groups[i])
ax.set_title("Grouped (столбцы рядом)")
ax.set_ylabel("Количество студентов")

# (3) 100% stacked: доля каждой группы внутри предмета
ax = axes[2]
totals = data.sum(axis=0)
data_pct = data / totals * 100
bottom = np.zeros(len(subjects))
for i in range(n):
    ax.bar(x, data_pct[i], bottom=bottom, color=colors[i], edgecolor="white",
           width=0.6, label=groups[i])
    for j in range(len(subjects)):
        ax.text(x[j], bottom[j] + data_pct[i][j] / 2, f"{data_pct[i][j]:.0f}%",
                ha="center", va="center", color="white", fontsize=9)
    bottom += data_pct[i]
ax.set_title("100% stacked (доли)")
ax.set_ylabel("Доля, %")
ax.set_ylim(0, 100)

# Общие подписи для всех трёх
for ax in axes:
    ax.set_xticks(x)
    ax.set_xticklabels(subjects, rotation=20)
    ax.grid(axis="y", alpha=0.4)
axes[0].legend()

print("Сумма по предметам:")
for j in range(len(subjects)):
    print(f"  {subjects[j]}: {totals[j]}")
print("Доли групп, %:")
for i in range(n):
    print(" ", groups[i], np.round(data_pct[i], 1))

plt.tight_layout()
plt.savefig("task_7-12_2.png", dpi=150)
plt.show()
