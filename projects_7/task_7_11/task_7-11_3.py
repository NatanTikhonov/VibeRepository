import numpy as np
import matplotlib.pyplot as plt

# Данные: 7 предметов, разбитых на 3 группы наук
inner_labels = ["Математика", "Физика",          # точные
                "История", "Литература",         # гуманитарные
                "Химия", "Биология", "География"]  # естественные
inner_sizes = [32, 21, 15, 14, 18, 10, 8]

# Внешнее кольцо: суммы по группам
outer_labels = ["Точные", "Гуманитарные", "Естественные"]
outer_sizes = [32 + 21, 15 + 14, 18 + 10 + 8]
total = sum(inner_sizes)

# Цвета групп и их оттенки для предметов (берём из colormap)
blues = plt.get_cmap("Blues")
oranges = plt.get_cmap("Oranges")
greens = plt.get_cmap("Greens")
outer_colors = [blues(0.8), oranges(0.7), greens(0.75)]
inner_colors = [blues(0.6), blues(0.4),
                oranges(0.55), oranges(0.35),
                greens(0.6), greens(0.45), greens(0.3)]

fig, ax = plt.subplots(figsize=(10, 9))

# Внешнее кольцо: группы наук
outer_wedges, outer_texts, outer_pct = ax.pie(
    outer_sizes, labels=outer_labels, colors=outer_colors, radius=1.0,
    startangle=90, counterclock=False, labeldistance=1.06,
    autopct="%1.0f%%", pctdistance=0.85,
    wedgeprops=dict(width=0.3, edgecolor="white", linewidth=2),
    textprops=dict(fontsize=12, fontweight="bold"))

# Внутреннее кольцо: отдельные предметы
wedges, texts = ax.pie(inner_sizes, labels=inner_labels, colors=inner_colors,
                       radius=0.7, startangle=90, counterclock=False,
                       labeldistance=0.79, rotatelabels=True,
                       wedgeprops=dict(width=0.3, edgecolor="white", linewidth=1.5),
                       textprops=dict(fontsize=9))
# Проценты на тёмном внешнем кольце делаем белыми
for t in outer_pct:
    t.set_color("white")
# Подписи предметов ставим по центру сегмента
for t in texts:
    t.set_horizontalalignment("center")
    t.set_verticalalignment("center")

# Текст в центральном отверстии
ax.text(0, 0, f"{total}\nвыборов", ha="center", va="center",
        fontsize=13, fontweight="bold")

ax.set_title("Nested donut: группа наук и предметы", fontsize=14)

for i in range(3):
    print(f"{outer_labels[i]}: {outer_sizes[i]} ({outer_sizes[i] / total * 100:.0f}%)")

plt.tight_layout()
plt.savefig("task_7-11_3.png", dpi=150)
plt.show()
