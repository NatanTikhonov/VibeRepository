import numpy as np
import matplotlib.pyplot as plt

# Данные: те же любимые предметы 100 студентов
labels = ["Математика", "Физика", "Химия", "История", "Биология"]
sizes = [32, 21, 18, 15, 14]
colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B2"]
total = sum(sizes)

fig, ax = plt.subplots(figsize=(11, 8))

# Кольцо: width=0.50 делает отверстие в центре
wedges, texts = ax.pie(sizes, colors=colors, startangle=90, counterclock=False,
                       wedgeprops=dict(width=0.50, edgecolor="white", linewidth=2))

# Текст в центре с общим числом студентов
ax.text(0, 0, f"Всего\n{total} студентов", ha="center", va="center",
        fontsize=14, fontweight="bold")

# Выноски для каждого сектора
for i in range(len(wedges)):
    wedge = wedges[i]
    # угол середины сектора
    angle = (wedge.theta1 + wedge.theta2) / 2
    rad = np.deg2rad(angle)
    # точка на внешнем краю кольца
    x_start = 1.0 * np.cos(rad)
    y_start = 1.0 * np.sin(rad)
    # конец наклонного отрезка
    x_mid = 1.2 * np.cos(rad)
    y_mid = 1.2 * np.sin(rad)
    # знак косинуса: справа или слева от центра
    if np.cos(rad) > 0:
        x_end = 1.5
        align = "left"
        x_text = x_end + 0.05
    else:
        x_end = -1.5
        align = "right"
        x_text = x_end - 0.05
    # наклонный отрезок и горизонтальный хвост
    ax.plot([x_start, x_mid], [y_start, y_mid], color=colors[i], lw=1.5)
    ax.plot([x_mid, x_end], [y_mid, y_mid], color=colors[i], lw=1.5)
    # подпись: название и процент
    percent = sizes[i] / total * 100
    ax.text(x_text, y_mid, f"{labels[i]}  {percent:.0f}%", ha=align, va="center",
            fontsize=11, fontweight="bold", color=colors[i])
    print(f"{labels[i]}: угол центра {angle:.1f}°, cos = {np.cos(rad):.2f}, подпись {align}")

ax.set_xlim(-2.4, 2.4)
ax.set_ylim(-1.5, 1.5)
ax.set_aspect("equal")
ax.set_title("Donut chart с выносками: любимые предметы", fontsize=14)

plt.tight_layout()
plt.savefig("task_7-11_2.png", dpi=150)
plt.show()
