import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Данные: часы подготовки и оценка 30 студентов,
# генерация как в примерах уроков 7-7 и 7-8 (seed = 7)
np.random.seed(7)
hours = np.random.uniform(1, 10, 30)
grades = hours * 7 + np.random.normal(0, 8, 30) + 20
grades = np.clip(grades, 0, 100)
n = len(hours)

# Линейная регрессия: наклон, сдвиг, r и p-значение
slope, intercept, r, p_value, se = stats.linregress(hours, grades)
print(f"Уравнение: y = {slope:.2f} * x + {intercept:.2f}")
print(f"r = {r:.3f}, r^2 = {r**2:.3f}, p = {p_value:.1e}, n = {n}")

# Остатки и стандартная ошибка регрессии s = sqrt(SSE / (n - 2))
predicted = slope * hours + intercept
residuals = grades - predicted
s = np.sqrt(np.sum(residuals ** 2) / (n - 2))

# Критическое значение t для 95% и n - 2 степеней свободы
t_crit = stats.t.ppf(0.975, n - 2)

# Точки линии регрессии
x_line = np.linspace(hours.min(), hours.max(), 200)
y_line = slope * x_line + intercept

# ДИ и ПИ по формулам
x_mean = np.mean(hours)
sxx = np.sum((hours - x_mean) ** 2)
ci = t_crit * s * np.sqrt(1 / n + (x_line - x_mean) ** 2 / sxx)
pi = t_crit * s * np.sqrt(1 + 1 / n + (x_line - x_mean) ** 2 / sxx)

# Полуширина интервалов в точке x = среднее (там они самые узкие)
ci_center = t_crit * s * np.sqrt(1 / n)
pi_center = t_crit * s * np.sqrt(1 + 1 / n)
print(f"s = {s:.2f}, t = {t_crit:.3f}")
print(f"В центре (x = {x_mean:.2f}): ДИ = ±{ci_center:.2f}, ПИ = ±{pi_center:.2f}")

# Оценка для n = 200 при том же разбросе s
n_big = 200
t_big = stats.t.ppf(0.975, n_big - 2)
ci_big = t_big * s * np.sqrt(1 / n_big)
pi_big = t_big * s * np.sqrt(1 + 1 / n_big)
print(f"Если n = 200: ДИ = ±{ci_big:.2f}, ПИ = ±{pi_big:.2f}")

fig, ax = plt.subplots(figsize=(10, 6))

# Широкая полоса ПИ (светлая) и узкая полоса ДИ (темнее)
ax.fill_between(x_line, y_line - pi, y_line + pi, color="#F4A261", alpha=0.25,
                label="95% ПИ (новое наблюдение)")
ax.fill_between(x_line, y_line - ci, y_line + ci, color="#E63946", alpha=0.35,
                label="95% ДИ (положение линии)")

# Линия регрессии и точки
ax.plot(x_line, y_line, color="#E63946", linewidth=2.5,
        label=f"y = {slope:.2f}x + {intercept:.2f}")
ax.scatter(hours, grades, color="#4C72B0", s=60, edgecolor="white", zorder=3,
           label="Студенты")

# Метрики модели в рамке
info = (f"y = {slope:.2f}x + {intercept:.2f}\n"
        f"r² = {r**2:.3f}\n"
        f"p = {p_value:.1e}\n"
        f"n = {n}")
ax.text(0.03, 0.97, info, transform=ax.transAxes, va="top", fontsize=11,
        bbox=dict(boxstyle="round", facecolor="white", edgecolor="gray"))

# Оформление
ax.set_title("Regression plot: часы подготовки и оценка (ДИ и ПИ 95%)")
ax.set_xlabel("Часы подготовки")
ax.set_ylabel("Оценка, баллы")
ax.legend(loc="lower right")
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("task_7-8_1.png", dpi=150)
plt.show()
