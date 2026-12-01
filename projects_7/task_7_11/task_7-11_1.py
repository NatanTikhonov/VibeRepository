import numpy as np
import matplotlib.pyplot as plt

# Данные: любимые предметы 100 студентов (из примера урока)
labels = ["Математика", "Физика", "Химия", "История", "Биология"]
sizes = [32, 21, 18, 15, 14]
colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B2"]

# Выдвигаем только лидера (самый большой сектор)
explode = [0, 0, 0, 0, 0]
leader = np.argmax(sizes)
explode[leader] = 0.08

fig, (ax_pie, ax_bar) = plt.subplots(1, 2, figsize=(14, 6))

# Круговая диаграмма: старт с 90°, по часовой, белые границы
wedges, texts, autotexts = ax_pie.pie(
    sizes, labels=labels, colors=colors, explode=explode,
    autopct="%1.1f%%", startangle=90, counterclock=False,
    wedgeprops=dict(edgecolor="white", linewidth=2),
    pctdistance=0.7, textprops=dict(fontsize=11))
for t in autotexts:
    t.set_color("white")
    t.set_fontweight("bold")
ax_pie.set_title("Pie chart: любимые предметы")

# Горизонтальный bar chart с теми же цветами
y = np.arange(len(labels))
ax_bar.barh(y, sizes, color=colors, edgecolor="white")
for i in range(len(sizes)):
    ax_bar.text(sizes[i] + 0.5, i, str(sizes[i]), va="center", fontsize=11)
ax_bar.set_yticks(y)
ax_bar.set_yticklabels(labels)
ax_bar.invert_yaxis()  # самый большой сверху
ax_bar.set_xlim(0, 37)
ax_bar.set_xlabel("Количество студентов")
ax_bar.set_title("Bar chart: те же данные")
ax_bar.grid(axis="x", alpha=0.4)

# Насколько близки вторая и третья категории
print(f"Вторая категория: {labels[1]} = {sizes[1]}, третья: {labels[2]} = {sizes[2]}")
print(f"Разница между ними: {sizes[1] - sizes[2]} студента, "
      f"угол секторов: {sizes[1] * 3.6:.1f}° и {sizes[2] * 3.6:.1f}°")

plt.tight_layout()
plt.savefig("task_7-11_1.png", dpi=150)
plt.show()
