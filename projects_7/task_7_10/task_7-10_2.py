import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from scipy import stats

# Данные: три группы по 30 студентов, 12 месяцев (средние из примеров урока)
np.random.seed(5)
months = ["Янв", "Фев", "Мар", "Апр", "Май", "Июн",
          "Июл", "Авг", "Сен", "Окт", "Ноя", "Дек"]
x = np.arange(12)
n = 30
base_a = np.array([55, 58, 62, 68, 72, 78, 75, 80, 74, 70, 63, 58], dtype=float)
base_b = np.array([60, 62, 65, 63, 70, 75, 72, 78, 76, 80, 77, 82], dtype=float)
base_c = np.array([50, 48, 52, 55, 58, 60, 57, 62, 65, 63, 68, 70], dtype=float)

# Сырые баллы: строка = месяц, столбец = студент
raw_a = np.random.normal(0, 8, (12, n)) + base_a.reshape(12, 1)
raw_b = np.random.normal(0, 8, (12, n)) + base_b.reshape(12, 1)
raw_c = np.random.normal(0, 8, (12, n)) + base_c.reshape(12, 1)

# Среднее и 95% ДИ для каждой группы
t_crit = stats.t.ppf(0.975, n - 1)
mean_a = raw_a.mean(axis=1)
mean_b = raw_b.mean(axis=1)
mean_c = raw_c.mean(axis=1)
ci_a = t_crit * raw_a.std(axis=1, ddof=1) / np.sqrt(n)
ci_b = t_crit * raw_b.std(axis=1, ddof=1) / np.sqrt(n)
ci_c = t_crit * raw_c.std(axis=1, ddof=1) / np.sqrt(n)

fig, ax = plt.subplots(figsize=(12, 6.5))

# Линии с планками ДИ
for mean, ci, color, label in [(mean_a, ci_a, "#4C72B0", "Группа A"),
                               (mean_b, ci_b, "#DD8452", "Группа B"),
                               (mean_c, ci_c, "#55A868", "Группа C")]:
    ax.errorbar(x, mean, yerr=ci, fmt="o-", color=color, lw=2,
                capsize=5, markerfacecolor="white", label=label, zorder=5)

# Ищем месяцы, где ДИ не пересекаются ни в одной паре (A,B), (A,C), (B,C)
low_a, high_a = mean_a - ci_a, mean_a + ci_a
low_b, high_b = mean_b - ci_b, mean_b + ci_b
low_c, high_c = mean_c - ci_c, mean_c + ci_c
sig_months = []
for i in range(12):
    ab_apart = high_a[i] < low_b[i] or high_b[i] < low_a[i]
    ac_apart = high_a[i] < low_c[i] or high_c[i] < low_a[i]
    bc_apart = high_b[i] < low_c[i] or high_c[i] < low_b[i]
    if ab_apart and ac_apart and bc_apart:
        sig_months.append(i)
        ax.axvspan(i - 0.4, i + 0.4, color="#E63946", alpha=0.10)
        ax.text(i, 92, "*", ha="center", fontsize=18,
                color="#E63946", fontweight="bold")

print("Месяцы, где ДИ всех трёх пар не пересекаются:",
      [months[i] for i in sig_months])

# Проверка одного месяца t-тестом (первый найденный месяц, все три пары)
if len(sig_months) > 0:
    m = sig_months[0]
    print(f"\nt-тест для месяца {months[m]}:")
    for name, g1, g2 in [("A и B", raw_a, raw_b),
                         ("A и C", raw_a, raw_c),
                         ("B и C", raw_b, raw_c)]:
        t_stat, p_value = stats.ttest_ind(g1[m], g2[m])
        print(f"  {name}: t = {t_stat:.2f}, p = {p_value:.2e}")

# Легенда с отдельной плашкой для выделения
sig_patch = mpatches.Patch(color="#E63946", alpha=0.25,
                           label="* ДИ всех пар не пересекаются")
handles, labels = ax.get_legend_handles_labels()
ax.legend(handles + [sig_patch], labels + [sig_patch.get_label()],
          loc="upper left")

# Оформление
ax.set_xticks(x)
ax.set_xticklabels(months)
ax.set_ylim(40, 96)
ax.set_xlabel("Месяц")
ax.set_ylabel("Балл (среднее ± 95% ДИ)")
ax.set_title("Сравнение трёх групп по месяцам с 95% ДИ")
ax.grid(alpha=0.4)

plt.tight_layout()
plt.savefig("task_7-10_2.png", dpi=150)
plt.show()
