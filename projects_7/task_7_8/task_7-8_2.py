import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Те же данные и та же модель, что в задании 1
np.random.seed(7)
hours = np.random.uniform(1, 10, 30)
grades = hours * 7 + np.random.normal(0, 8, 30) + 20
grades = np.clip(grades, 0, 100)
n = len(hours)

slope, intercept, r, p_value, se = stats.linregress(hours, grades)

# Предсказания, остатки и стандартизованные остатки
predicted = slope * hours + intercept
residuals = grades - predicted
s = np.sqrt(np.sum(residuals ** 2) / (n - 2))
std_residuals = residuals / s
sqrt_abs_std = np.sqrt(np.abs(std_residuals))

# Числа для проверки допущений
print(f"Среднее остатков: {residuals.mean():.3f}")
print(f"Остатки от {residuals.min():.1f} до {residuals.max():.1f}")
print("Оценок, обрезанных на 100:", np.sum(grades == 100))
shapiro_stat, shapiro_p = stats.shapiro(residuals)
print(f"Тест Шапиро-Уилка для остатков: W = {shapiro_stat:.3f}, p = {shapiro_p:.3f}")
r_spread, p_spread = stats.pearsonr(predicted, sqrt_abs_std)
print(f"Связь разброса с предсказанием (Scale-Location): r = {r_spread:.2f}, p = {p_spread:.3f}")

fig, axes = plt.subplots(2, 2, figsize=(13, 10))

# 1. Остатки и предсказанные значения: линейность (L)
axes[0][0].scatter(predicted, residuals, color="#4C72B0", s=50)
axes[0][0].axhline(0, color="red", linestyle="--")
axes[0][0].set_title("1. Остатки и предсказанные значения\n(линейность, L)")
axes[0][0].set_xlabel("Предсказанная оценка ŷ")
axes[0][0].set_ylabel("Остаток ε = y - ŷ")

# 2. Q-Q plot: нормальность остатков (N)
(theor_q, sample_q), (qq_slope, qq_intercept, qq_r) = stats.probplot(residuals)
axes[0][1].scatter(theor_q, sample_q, color="#4C72B0", s=50)
axes[0][1].plot(theor_q, qq_slope * theor_q + qq_intercept, color="red", linestyle="--")
axes[0][1].set_title("2. Q-Q plot\n(нормальность остатков, N)")
axes[0][1].set_xlabel("Теоретические квантили")
axes[0][1].set_ylabel("Квантили остатков")

# 3. Scale-Location: одинаковый разброс (E)
axes[1][0].scatter(predicted, sqrt_abs_std, color="#4C72B0", s=50)
axes[1][0].axhline(sqrt_abs_std.mean(), color="red", linestyle="--")
axes[1][0].set_title("3. Scale-Location\n(равный разброс, E)")
axes[1][0].set_xlabel("Предсказанная оценка ŷ")
axes[1][0].set_ylabel("√|стандартизованный остаток|")

# 4. Гистограмма остатков и нормальная кривая (N)
axes[1][1].hist(residuals, bins=8, density=True, color="#4C72B0",
                edgecolor="white", alpha=0.8)
x_norm = np.linspace(residuals.min() - 3, residuals.max() + 3, 200)
axes[1][1].plot(x_norm, stats.norm.pdf(x_norm, residuals.mean(), residuals.std()),
                color="red", linestyle="--", label="Нормальное распределение")
axes[1][1].set_title("4. Гистограмма остатков\n(нормальность, N)")
axes[1][1].set_xlabel("Остаток ε")
axes[1][1].set_ylabel("Плотность")
axes[1][1].legend()

# Сетка на всех графиках
for row in axes:
    for ax in row:
        ax.grid(alpha=0.3)

fig.suptitle("Диагностика остатков модели «часы подготовки → оценка»", fontsize=14)
plt.tight_layout()
plt.savefig("task_7-8_2.png", dpi=150)
plt.show()
