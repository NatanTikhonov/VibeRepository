import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from lifelines import KaplanMeierFitter
from lifelines.statistics import logrank_test

# Данные: три группы по 50 студентов, время до отчисления в семестрах
# (генерация как в примере урока: экспонента, обрезка 0.5-10, 25% цензурированных)
np.random.seed(42)
n = 50
T_a = np.clip(np.random.exponential(8, n), 0.5, 10)   # хороший результат
E_a = (np.random.rand(n) > 0.25).astype(int)
T_b = np.clip(np.random.exponential(5, n), 0.5, 10)   # средний
E_b = (np.random.rand(n) > 0.25).astype(int)
T_c = np.clip(np.random.exponential(3, n), 0.5, 10)   # плохой
E_c = (np.random.rand(n) > 0.25).astype(int)

groups = [("Группа A (scale=8)", T_a, E_a, "#55A868"),
          ("Группа B (scale=5)", T_b, E_b, "#4C72B0"),
          ("Группа C (scale=3)", T_c, E_c, "#E63946")]

fig = plt.figure(figsize=(12, 9))
gs = GridSpec(2, 1, height_ratios=[3, 1], hspace=0.15)
ax_s = fig.add_subplot(gs[0])
ax_t = fig.add_subplot(gs[1], sharex=ax_s)

# Кривые Каплана-Мейера с 95% ДИ
time_points = np.arange(0, 11, 1)
at_risk = []
for label, T, E, color in groups:
    kmf = KaplanMeierFitter()
    kmf.fit(T, E, label=label)
    kmf.plot_survival_function(ax=ax_s, ci_show=True, color=color, ci_alpha=0.15, lw=2)
    print(f"{label}: событий {E.sum()}, цензур. {(E == 0).sum()}, "
          f"медиана = {kmf.median_survival_time_:.2f} сем.")
    # число студентов под риском (ещё учатся) в каждый момент времени
    row = []
    for t in time_points:
        row.append(int((T >= t).sum()))
    at_risk.append(row)

# Попарные log-rank тесты
lr_ab = logrank_test(T_a, T_b, event_observed_A=E_a, event_observed_B=E_b)
lr_ac = logrank_test(T_a, T_c, event_observed_A=E_a, event_observed_B=E_c)
lr_bc = logrank_test(T_b, T_c, event_observed_A=E_b, event_observed_B=E_c)
print(f"A vs B: p = {lr_ab.p_value:.4f}")
print(f"A vs C: p = {lr_ac.p_value:.4f}")
print(f"B vs C: p = {lr_bc.p_value:.4f}")

text = (f"Log-rank тест:\n"
        f"A vs B: p = {lr_ab.p_value:.4f}\n"
        f"A vs C: p = {lr_ac.p_value:.4f}\n"
        f"B vs C: p = {lr_bc.p_value:.4f}")
ax_s.text(0.98, 0.97, text, transform=ax_s.transAxes, ha="right", va="top",
          fontsize=10, bbox=dict(boxstyle="round", fc="white", ec="lightgray"))

ax_s.set_xlim(-0.3, 10.5)
ax_s.set_ylim(0, 1.05)
ax_s.set_xlabel("")
ax_s.set_ylabel("S(t): доля не отчисленных")
ax_s.set_title("Кривые выживаемости трёх групп (Каплан-Мейер, 95% ДИ)")
ax_s.legend(loc="lower left")
ax_s.grid(alpha=0.4)
ax_s.tick_params(labelbottom=False)

# At-risk table под графиком: строки = группы, столбцы = моменты времени
for row_i in range(3):
    label, T, E, color = groups[row_i]
    for k in range(len(time_points)):
        ax_t.text(time_points[k], row_i, str(at_risk[row_i][k]), ha="center",
                  va="center", fontsize=10, color=color, fontweight="bold")
ax_t.set_ylim(2.6, -0.6)   # первая группа сверху
ax_t.set_yticks([0, 1, 2])
ax_t.set_yticklabels(["Группа A", "Группа B", "Группа C"])
for k in range(3):
    ax_t.get_yticklabels()[k].set_color(groups[k][3])
ax_t.set_xticks(time_points)
ax_t.set_xlabel("Время (семестры)")
ax_t.set_title("Под риском (ещё учатся)", fontsize=10)
ax_t.spines[["top", "right"]].set_visible(False)

plt.savefig("task_7-15_1.png", dpi=150, bbox_inches="tight")
plt.show()
