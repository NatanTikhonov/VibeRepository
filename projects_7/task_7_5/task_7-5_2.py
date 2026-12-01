import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Данные: три группы студентов по 80 человек с разной формой распределения
np.random.seed(7)
group_a = np.random.normal(72, 8, 80)                    # нормальное
group_b = np.concatenate([np.random.normal(30, 6, 40),
                          np.random.normal(70, 6, 40)])  # два пика
group_c = np.clip(np.random.exponential(18, 80) + 30, 0, 100)  # скос вправо

groups = [group_a, group_b, group_c]
group_names = ["Группа A\n(нормальная)", "Группа B\n(два пика)", "Группа C\n(скос)"]
colors = ["#4C72B0", "#DD8452", "#55A868"]

# Сдвиг точек вправо от центра. Считаем один раз,
# чтобы на всех трёх панелях точки стояли одинаково
jitters = []
for group in groups:
    jitters.append(np.random.uniform(0.04, 0.32, len(group)))

# Какое значение bw выбирает scipy сам (правило Скотта)
auto_bw = stats.gaussian_kde(group_b).factor
print(f"Автоматический bw_method (правило Скотта, n = 80): {auto_bw:.2f}")

# Три значения bandwidth, которые сравниваем
bw_values = [0.2, 0.5, 1.0]

fig, axes = plt.subplots(1, 3, figsize=(16, 6), sharey=True)

for k in range(3):
    ax = axes[k]
    bw = bw_values[k]

    for i in range(3):
        data = groups[i]
        x_center = i + 1

        # Левая половина: KDE с выбранным bw_method
        kde = stats.gaussian_kde(data, bw_method=bw)
        y = np.linspace(data.min(), data.max(), 300)
        half_width = kde(y) / kde(y).max() * 0.38
        ax.fill_betweenx(y, x_center - half_width, x_center,
                         color=colors[i], alpha=0.7)

        # Правая половина: точки с горизонтальным сдвигом
        ax.scatter(x_center + jitters[i], data, color=colors[i],
                   s=12, alpha=0.4)

    ax.set_title(f"bw_method = {bw}")
    ax.set_xticks([1, 2, 3])
    ax.set_xticklabels(group_names)
    ax.grid(axis="y", alpha=0.3)

axes[0].set_ylabel("Оценка, баллы")
fig.suptitle("Half violin plot: влияние bandwidth на форму (слева KDE, справа точки)")
plt.tight_layout()
plt.savefig("task_7-5_2.png", dpi=150)
plt.show()
