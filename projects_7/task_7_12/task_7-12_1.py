import numpy as np
import matplotlib.pyplot as plt

# Данные: число студентов по предметам (столбцы) в 4 группах (строки), из примера урока
subjects = ["Математика", "Физика", "Химия", "История", "Биология"]
groups = ["Группа A", "Группа B", "Группа C", "Группа D"]
data = np.array([
    [32, 21, 18, 15, 14],   # Группа A
    [28, 25, 20, 17, 10],   # Группа B
    [35, 18, 22, 13, 12],   # Группа C
    [30, 23, 19, 16, 12],   # Группа D
])
colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52"]
x = np.arange(len(subjects))

fig, ax = plt.subplots(figsize=(11, 7))

# Рисуем сегменты по очереди, bottom накапливается
bottom = np.zeros(len(subjects))
for i in range(len(groups)):
    ax.bar(x, data[i], bottom=bottom, color=colors[i], edgecolor="white",
           width=0.6, label=groups[i])
    # Белая подпись внутри сегмента, если значение >= 8
    for j in range(len(subjects)):
        if data[i][j] >= 8:
            ax.text(x[j], bottom[j] + data[i][j] / 2, str(data[i][j]),
                    ha="center", va="center", color="white", fontweight="bold")
    print(f"{groups[i]}: сегмент начинается с высоты {bottom.astype(int)}")
    bottom += data[i]

# Итоговая сумма над каждым столбцом
for j in range(len(subjects)):
    ax.text(x[j], bottom[j] + 1.5, str(int(bottom[j])), ha="center",
            fontsize=12, fontweight="bold")

print("Итого по предметам:")
for j in range(len(subjects)):
    print(f"  {subjects[j]}: {bottom[j]:.0f}")
print("Максимум:", subjects[np.argmax(bottom)], int(bottom.max()))

# Оформление
ax.set_xticks(x)
ax.set_xticklabels(subjects)
ax.set_ylim(0, 140)
ax.set_xlabel("Предмет")
ax.set_ylabel("Количество студентов")
ax.set_title("Stacked bar: студенты по предметам и группам")
ax.legend(loc="upper right")
ax.grid(axis="y", alpha=0.4)

plt.tight_layout()
plt.savefig("task_7-12_1.png", dpi=150)
plt.show()
