import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Данные: три группы студентов по 25 человек.
# Для каждого студента: часы сна, оценка и число пропущенных занятий.
# Связь сна и оценки в группах задана разной силы
np.random.seed(21)
n = 25

sleep_morning = np.random.uniform(5, 9, n)
score_morning = np.clip(20 + 7 * sleep_morning + np.random.normal(0, 5, n), 0, 100)
absences_morning = np.random.randint(0, 31, n)

sleep_day = np.random.uniform(5, 9, n)
score_day = np.clip(40 + 4 * sleep_day + np.random.normal(0, 8, n), 0, 100)
absences_day = np.random.randint(0, 31, n)

sleep_evening = np.random.uniform(4, 8, n)
score_evening = np.clip(65 + 1 * sleep_evening + np.random.normal(0, 10, n), 0, 100)
absences_evening = np.random.randint(0, 31, n)

# Списки, чтобы нарисовать три группы в одном цикле
names = ["Утро", "День", "Вечер"]
sleeps = [sleep_morning, sleep_day, sleep_evening]
scores = [score_morning, score_day, score_evening]
absences = [absences_morning, absences_day, absences_evening]
colors = ["#4C72B0", "#DD8452", "#55A868"]

fig, ax = plt.subplots(figsize=(11, 7))

for i in range(3):
    # Пузыри: размер = пропуски * 3 (как в указании к заданию)
    ax.scatter(sleeps[i], scores[i], s=absences[i] * 3, color=colors[i],
               alpha=0.55, edgecolor="black", linewidth=0.5,
               label=f"{names[i]}")

    # Линия тренда и коэффициент корреляции r
    slope, intercept, r, p, se = stats.linregress(sleeps[i], scores[i])
    x_line = np.linspace(sleeps[i].min(), sleeps[i].max(), 100)
    ax.plot(x_line, slope * x_line + intercept, color=colors[i],
            linestyle="--", linewidth=2)

    # Подпись r справа от конца линии
    ax.text(x_line[-1] + 0.05, slope * x_line[-1] + intercept, f"r = {r:.2f}",
            color=colors[i], fontsize=11, fontweight="bold", va="center",
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.8))

    print(f"{names[i]}: r = {r:.2f}, наклон = {slope:.2f} балла за час сна, "
          f"p = {p:.1e}, средние пропуски = {absences[i].mean():.1f}")

# Оформление
ax.set_title("Bubble chart: часы сна и оценка по группам\n"
             "(размер пузыря = число пропущенных занятий)")
ax.set_xlabel("Часы сна")
ax.set_ylabel("Оценка, баллы")
ax.set_xlim(3.5, 10)
legend = ax.legend(title="Группа", loc="lower right")
# В легенде делаем все кружки одного размера, иначе берётся размер первого пузыря
for handle in legend.legend_handles:
    handle.set_sizes([60])
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("task_7-7_1.png", dpi=150)
plt.show()
