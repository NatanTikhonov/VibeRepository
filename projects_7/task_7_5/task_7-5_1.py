import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Данные: оценки 30 студентов, как в примере урока 7-1
# (случайные значения внутри интервалов, seed = 42)
np.random.seed(42)
grades = np.concatenate([
    np.random.uniform(0, 20, 2),
    np.random.uniform(20, 40, 5),
    np.random.uniform(40, 60, 10),
    np.random.uniform(60, 80, 9),
    np.random.uniform(80, 100, 4),
])

# Статистики для встроенного boxplot и маркеров
q1 = np.percentile(grades, 25)
median = np.percentile(grades, 50)
q3 = np.percentile(grades, 75)
mean = np.mean(grades)
print(f"Q1 = {q1:.1f}, медиана = {median:.1f}, Q3 = {q3:.1f}")
print(f"Среднее = {mean:.1f}")
print(f"Среднее минус медиана = {mean - median:.1f}")

# KDE вручную через scipy (ширина полосы по умолчанию, правило Скотта)
kde = stats.gaussian_kde(grades)
y = np.linspace(grades.min(), grades.max(), 300)
density = kde(y)

# Ширина скрипки: плотность, нормированная так, чтобы максимум был 0.4
half_width = density / density.max() * 0.4

plt.figure(figsize=(7, 7))

# Силуэт скрипки: отражаем KDE влево и вправо от x = 1
plt.fill_betweenx(y, 1 - half_width, 1 + half_width, color="#8DA0CB", alpha=0.6)
plt.plot(1 - half_width, y, color="#3B528B", linewidth=1.5)
plt.plot(1 + half_width, y, color="#3B528B", linewidth=1.5)

# Встроенный boxplot: толстая линия от Q1 до Q3 и короткие линии Q1, медианы, Q3
plt.vlines(1, q1, q3, color="black", linewidth=8)
plt.hlines([q1, median, q3], 0.92, 1.08, color="black", linewidth=2)

# Маркеры: медиана - белая точка, среднее - красный треугольник
plt.scatter(1, median, color="white", edgecolor="black", s=90, zorder=5,
            label=f"Медиана = {median:.1f}")
plt.scatter(1.12, mean, marker="^", color="#E63946", s=110, zorder=5,
            label=f"Среднее = {mean:.1f}")

# Подписи квартилей справа от скрипки
plt.text(1.45, q1, f"Q1 = {q1:.1f}", va="center", fontsize=10)
plt.text(1.45, median, f"Медиана = {median:.1f}", va="center", fontsize=10)
plt.text(1.45, q3, f"Q3 = {q3:.1f}", va="center", fontsize=10)

# Оформление
plt.title("Violin plot (вручную через gaussian_kde): оценки 30 студентов")
plt.ylabel("Оценка, баллы")
plt.xticks([1], ["Все студенты"])
plt.xlim(0.4, 1.9)
plt.legend(loc="upper left")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("task_7-5_1.png", dpi=150)
plt.show()
