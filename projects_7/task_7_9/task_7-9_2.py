import numpy as np
import matplotlib.pyplot as plt

# Данные: 20 недель, средний балл и посещаемость (генерация как в примере урока)
np.random.seed(9)
weeks = np.arange(1, 21)
scores = 50 + np.cumsum(np.random.normal(1.5, 3, 20))
scores = np.clip(scores, 40, 100)
missed = np.array([2, 3, 1, 0, 2, 3, 4, 2, 1, 0, 1, 2, 3, 1, 0, 0, 1, 2, 1, 0])
attendance = np.clip(100 - missed * 8 + np.random.normal(0, 3, 20), 50, 100)

fig, ax1 = plt.subplots(figsize=(13, 6))
ax2 = ax1.twinx()  # вторая ось Y справа

# Левая ось: средний балл
ax1.plot(weeks, scores, color="#4C72B0", lw=2.3, marker="o",
         markerfacecolor="white", label="Средний балл (левая ось)")

# Правая ось: посещаемость
ax2.plot(weeks, attendance, color="#DD8452", lw=2, linestyle="--",
         marker="s", markersize=5, label="Посещаемость, % (правая ось)")

# Вертикальные линии событий с подписями
# (подпись экзамена выравниваем вправо, чтобы не залезала на правую ось)
events = {5: "Контрольная", 10: "Каникулы", 20: "Финальный экзамен"}
for week, text in events.items():
    ax1.axvline(week, color="gray", lw=1.5, linestyle=":")
    if week == 20:
        align = "right"
    else:
        align = "center"
    ax1.text(week, 104, text, ha=align, fontsize=9,
             bbox=dict(boxstyle="round", fc="white", ec="lightgray"))

# Подготовка к экзамену: последние 3 недели
ax1.axvspan(17.5, 20.5, color="#C44E52", alpha=0.12,
            label="Подготовка к экзамену")

# Общая легенда для двух осей
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="lower right")

# Оформление
ax1.set_xticks(weeks)
ax1.set_xlim(0.5, 21)
ax1.set_ylim(35, 110)
ax2.set_ylim(40, 115)
ax1.set_xlabel("Неделя семестра")
ax1.set_ylabel("Средний балл", color="#4C72B0")
ax2.set_ylabel("Посещаемость, %", color="#DD8452")
ax1.set_title("Средний балл и посещаемость по неделям", pad=25)
ax1.grid(alpha=0.4)

# Связь посещаемости и баллов: корреляция Пирсона
r_level = np.corrcoef(scores, attendance)[0, 1]
r_change = np.corrcoef(np.diff(scores), np.diff(attendance))[0, 1]
print(f"Балл: с {scores[0]:.1f} до {scores[-1]:.1f}")
print(f"Посещаемость: от {attendance.min():.1f}% до {attendance.max():.1f}%")
print(f"Корреляция балла и посещаемости: r = {r_level:.2f}")
print(f"Корреляция недельных изменений: r = {r_change:.2f}")

plt.tight_layout()
plt.savefig("task_7-9_2.png", dpi=150)
plt.show()
