import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter1d

# Данные: средний балл трёх групп по 12 месяцам (из примера урока)
months = ["Янв", "Фев", "Мар", "Апр", "Май", "Июн",
          "Июл", "Авг", "Сен", "Окт", "Ноя", "Дек"]
x = np.arange(12)
y_a = np.array([55, 58, 62, 68, 72, 78, 75, 80, 74, 70, 63, 58])
y_b = np.array([60, 62, 65, 63, 70, 75, 72, 78, 76, 80, 77, 82])
y_c = np.array([50, 48, 52, 55, 58, 60, 57, 62, 65, 63, 68, 70])

color_a = "#4C72B0"
color_b = "#DD8452"
color_c = "#55A868"

# Скользящее среднее для группы A, окно = 3
y_a_smooth = uniform_filter1d(y_a.astype(float), size=3)

fig, ax = plt.subplots(figsize=(11, 6))

# Линии групп, зона ±3 балла и подпись последнего значения справа
for y, color, label in [(y_a, color_a, "Группа A"),
                        (y_b, color_b, "Группа B"),
                        (y_c, color_c, "Группа C")]:
    ax.plot(x, y, color=color, lw=2, marker="o", markersize=6,
            markerfacecolor="white", label=label)
    ax.fill_between(x, y - 3, y + 3, color=color, alpha=0.12)
    ax.text(11.2, y[-1], str(y[-1]), va="center", fontsize=10,
            color=color, fontweight="bold")

# Скользящее среднее группы A пунктиром того же цвета
ax.plot(x, y_a_smooth, color=color_a, lw=1.8, linestyle="--",
        label="Группа A, скользящее среднее (окно 3)")

# Разрыв между группами: максимум минус минимум в каждом месяце
all_groups = np.array([y_a, y_b, y_c])
gap = all_groups.max(axis=0) - all_groups.min(axis=0)
max_month = np.argmax(gap)
print("Разрыв (макс. - мин.) по месяцам, баллы:")
for i in range(12):
    print(f"  {months[i]}: {gap[i]}")
print(f"Максимальный разрыв: {months[max_month]}, разница {gap[max_month]}")

# Оформление
ax.set_xticks(x)
ax.set_xticklabels(months)
ax.set_xlim(-0.4, 12)
ax.set_xlabel("Месяц")
ax.set_ylabel("Средний балл")
ax.set_title("Средний балл трёх групп по месяцам")
ax.legend(loc="upper left")
ax.grid(alpha=0.4)

plt.tight_layout()
plt.savefig("task_7-9_1.png", dpi=150)
plt.show()
