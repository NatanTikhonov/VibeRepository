import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde
from lifelines import KaplanMeierFitter, NelsonAalenFitter

# Данные: 120 студентов, время до отчисления (пример урока, seed 7)
np.random.seed(7)
n = 120
T = np.clip(np.random.exponential(5.5, n), 0.5, 10)
E = (np.random.rand(n) > 0.25).astype(int)   # 1 = отчислен, 0 = цензурирован

# S(t): Каплан-Мейер
kmf = KaplanMeierFitter()
kmf.fit(T, E, label="S(t)")
median = kmf.median_survival_time_

# H(t): кумулятивный хазард Нельсона-Аалена
naf = NelsonAalenFitter()
naf.fit(T, E, label="H(t)")

# f(t): KDE только по наблюдаемым событиям (E == 1)
event_times = T[E == 1]
kde = gaussian_kde(event_times)
t_grid = np.linspace(0, 10.5, 300)
density = kde(t_grid)

fig, axes = plt.subplots(1, 3, figsize=(17, 5.5))

# (1) S(t)
kmf.plot_survival_function(ax=axes[0], color="#4C72B0", ci_alpha=0.15)
axes[0].set_title("S(t): функция выживаемости (Каплан-Мейер)")
axes[0].set_ylabel("S(t)")

# (2) H(t)
naf.plot_cumulative_hazard(ax=axes[1], color="#C44E52", ci_alpha=0.15)
axes[1].set_title("H(t): кумулятивный хазард (Нельсон-Аален)")
axes[1].set_ylabel("H(t)")

# (3) f(t)
axes[2].plot(t_grid, density, color="#55A868", lw=2, label="KDE событий")
axes[2].fill_between(t_grid, density, color="#55A868", alpha=0.2)
axes[2].set_title("f(t): плотность времён событий (KDE, E = 1)")
axes[2].set_ylabel("Плотность")

# Вертикальная линия медианы на всех трёх графиках
for ax in axes:
    ax.axvline(median, color="black", linestyle="--", lw=1.5,
               label=f"Медиана = {median:.2f} сем.")
    ax.set_xlabel("Время (семестры)")
    ax.set_xlim(0, 10.5)
    ax.grid(alpha=0.4)
    ax.legend(fontsize=9)

# Проверка H(t) = -ln S(t) в нескольких точках
print(f"n = {n}, событий = {E.sum()}, цензурированных = {(E == 0).sum()}")
print(f"Медиана выживаемости: {median:.2f} семестра")
print(" t    S(t)    -ln S(t)   H(t) Н-А   разница")
for t in [1, 2, 4, 6, 8]:
    s_t = kmf.survival_function_at_times(t).values[0]
    h_t = naf.cumulative_hazard_at_times(t).values[0]
    print(f"{t:2d}   {s_t:.3f}   {-np.log(s_t):.3f}      {h_t:.3f}      {h_t + np.log(s_t):.3f}")

plt.tight_layout()
plt.savefig("task_7-15_2.png", dpi=150)
plt.show()
