import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Данные: группа A, 30 студентов в каждом из 12 месяцев (генерация как в примере урока)
np.random.seed(5)
months = ["Янв", "Фев", "Мар", "Апр", "Май", "Июн",
          "Июл", "Авг", "Сен", "Окт", "Ноя", "Дек"]
x = np.arange(12)
base = np.array([55, 58, 62, 68, 72, 78, 75, 80, 74, 70, 63, 58], dtype=float)
n_rep = 30
raw = np.random.normal(0, 8, (12, n_rep)) + base.reshape(12, 1)

# Среднее по формуле: сумма / n
mean = raw.sum(axis=1) / n_rep

# Выборочное стандартное отклонение: корень из суммы квадратов отклонений / (n - 1)
deviations = raw - mean.reshape(12, 1)
std = np.sqrt((deviations ** 2).sum(axis=1) / (n_rep - 1))

# Стандартная ошибка среднего: std / корень из n
sem = std / np.sqrt(n_rep)

# 95% ДИ: t* * SEM, t* берём из таблицы t-распределения (n - 1 степеней свободы)
t_crit = stats.t.ppf(0.975, n_rep - 1)
ci = t_crit * sem

print(f"n = {n_rep}, t* = {t_crit:.3f}")
print(f"Средняя ширина планки (полуширина): std = {std.mean():.2f}, "
      f"SEM = {sem.mean():.2f}, CI = {ci.mean():.2f}")

# Три графика рядом с общей шкалой Y
fig, axes = plt.subplots(1, 3, figsize=(16, 5.5), sharey=True)
errors = [std, sem, ci]
titles = ["Среднее ± std", "Среднее ± SEM", "Среднее ± 95% ДИ"]
colors = ["#4C72B0", "#DD8452", "#55A868"]

for i in range(3):
    ax = axes[i]
    ax.errorbar(x, mean, yerr=errors[i], fmt="o-", color=colors[i],
                lw=2, capsize=5, markerfacecolor="white")
    ax.set_title(titles[i])
    ax.set_xticks(x)
    ax.set_xticklabels(months, rotation=45)
    ax.set_xlabel("Месяц")
    ax.grid(alpha=0.4)

axes[0].set_ylabel("Балл")
axes[0].set_ylim(35, 100)
fig.suptitle(f"Группа A: три вида планок погрешностей (n = {n_rep} в месяц)")

# Проверка: как меняются SEM и CI при разном n
print("\nПроверка для разных n:")
for n_test in [5, 30, 200]:
    test_raw = np.random.normal(0, 8, (12, n_test)) + base.reshape(12, 1)
    test_mean = test_raw.sum(axis=1) / n_test
    test_dev = test_raw - test_mean.reshape(12, 1)
    test_std = np.sqrt((test_dev ** 2).sum(axis=1) / (n_test - 1))
    test_sem = test_std / np.sqrt(n_test)
    test_t = stats.t.ppf(0.975, n_test - 1)
    test_ci = test_t * test_sem
    print(f"  n = {n_test:3d}: t* = {test_t:.3f}, SEM = {test_sem.mean():.2f}, "
          f"CI = {test_ci.mean():.2f}, CI - SEM = {test_ci.mean() - test_sem.mean():.2f}, "
          f"CI / SEM = {test_ci.mean() / test_sem.mean():.2f}")

plt.tight_layout()
plt.savefig("task_7-10_1.png", dpi=150)
plt.show()
