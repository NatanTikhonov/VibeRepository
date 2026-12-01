import numpy as np
import matplotlib.pyplot as plt

# Данные: средний балл 5 предметов по 12 месяцам (из примера урока)
subjects = ["Математика", "Физика", "Химия", "История", "Биология"]
months = ["Янв", "Фев", "Мар", "Апр", "Май", "Июн",
          "Июл", "Авг", "Сен", "Окт", "Ноя", "Дек"]
data = np.array([
    [55, 58, 62, 68, 72, 78, 75, 80, 74, 70, 63, 58],
    [60, 62, 65, 63, 70, 75, 72, 78, 76, 72, 65, 62],
    [48, 50, 54, 58, 62, 66, 63, 68, 65, 60, 55, 50],
    [70, 72, 74, 76, 78, 80, 78, 82, 79, 75, 72, 70],
    [52, 54, 57, 60, 64, 68, 65, 70, 67, 63, 57, 53],
], dtype=float)

fig, ax = plt.subplots(figsize=(13, 5))

# Тепловая карта, границы шкалы заданы вручную: 40 и 90
im = ax.imshow(data, cmap="RdYlGn", vmin=40, vmax=90, aspect="auto")

# Числа в ячейках: белые на крайних цветах, тёмные на светлых
for i in range(data.shape[0]):
    for j in range(data.shape[1]):
        value = data[i, j]
        if value < 55 or value > 80:
            text_color = "white"
        else:
            text_color = "#1A1A2E"
        ax.text(j, i, f"{value:.0f}", ha="center", va="center",
                color=text_color, fontsize=10, fontweight="bold")

# Белые линии между ячейками
for i in range(data.shape[0] + 1):
    ax.axhline(i - 0.5, color="white", lw=1.5)
for j in range(data.shape[1] + 1):
    ax.axvline(j - 0.5, color="white", lw=1.5)

# Оформление
cbar = fig.colorbar(im, ax=ax)
cbar.set_label("Средний балл")
ax.set_xticks(range(12))
ax.set_xticklabels(months)
ax.set_yticks(range(5))
ax.set_yticklabels(subjects)
ax.set_xlabel("Месяц")
ax.set_title("Успеваемость по предметам и месяцам (vmin=40, vmax=90)")

# Максимум и самая ровная строка
row, col = np.unravel_index(np.argmax(data), data.shape)
print(f"Максимум: {data[row, col]:.0f}, {subjects[row]}, {months[col]}")
row_std = data.std(axis=1)
row_range = data.max(axis=1) - data.min(axis=1)
for i in range(5):
    print(f"{subjects[i]}: std = {row_std[i]:.2f}, размах = {row_range[i]:.0f}")
print("Самая равномерная строка:", subjects[np.argmin(row_std)])

plt.tight_layout()
plt.savefig("task_7-13_1.png", dpi=150)
plt.show()
