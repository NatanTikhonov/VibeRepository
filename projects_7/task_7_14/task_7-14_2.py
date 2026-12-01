import numpy as np
import matplotlib.pyplot as plt

# Те же данные о посещаемости, что в задании 1
np.random.seed(7)
n_students = 20
n_weeks = 16
weeks = np.arange(1, n_weeks + 1)
attend = (np.random.rand(n_students, n_weeks) < 0.75).astype(int)
attend[:, 7:9] = 0
attend[:, 15] = 1

# Балл за занятие: только там, где студент был, иначе NaN
random_scores = np.random.uniform(40, 100, (n_students, n_weeks))
scores = np.where(attend == 1, random_scores, np.nan)

fig, axes = plt.subplots(1, 3, figsize=(18, 7))

# (1) Вертикальные тики
ax = axes[0]
for i in range(n_students):
    ax.vlines(weeks[attend[i] == 1], i + 0.6, i + 1.4, color="#4C72B0", lw=2.5)
ax.set_ylim(0.5, n_students + 0.5)
ax.invert_yaxis()
ax.set_title("Вертикальные тики")
ax.set_ylabel("Студент")

# (2) Цветные точки: цвет = балл за занятие
ax = axes[1]
for i in range(n_students):
    sc = ax.scatter(weeks, np.full(n_weeks, i + 1), c=scores[i], cmap="RdYlGn",
                    vmin=40, vmax=100, s=60, edgecolor="gray", linewidth=0.5)
ax.set_ylim(0.5, n_students + 0.5)
ax.invert_yaxis()
ax.set_title("Цветные точки (балл за занятие)")
fig.colorbar(sc, ax=ax, label="Балл", shrink=0.8)

# (3) Бинарная heatmap
ax = axes[2]
ax.imshow(attend, cmap="Greys", aspect="auto", vmin=0, vmax=1,
          extent=[0.5, n_weeks + 0.5, n_students + 0.5, 0.5])
ax.set_title("Бинарная heatmap (чёрный = был)")

# Общие подписи
for ax in axes:
    ax.set_xticks(weeks)
    ax.set_xlim(0.5, n_weeks + 0.5)
    ax.set_yticks(range(1, n_students + 1))
    ax.tick_params(axis="y", labelsize=8)
    ax.set_xlabel("Неделя")

fig.suptitle("Три варианта raster plot для одной матрицы посещаемости")

print(f"Всего посещений: {attend.sum()} из {attend.size}")
print(f"Средний балл за посещённые занятия: {np.nanmean(scores):.1f}")

plt.tight_layout()
plt.savefig("task_7-14_2.png", dpi=150)
plt.show()
