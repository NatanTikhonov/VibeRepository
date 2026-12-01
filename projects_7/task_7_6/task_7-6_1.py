import numpy as np
import matplotlib.pyplot as plt

# Данные из примера урока: оценки 30 студентов,
# каждая оценка заменена серединой своего интервала
np.random.seed(5)
grades = np.array([10]*2 + [30]*5 + [50]*10 + [70]*9 + [90]*4, dtype=float)
median = np.median(grades)
print("Медиана =", median)

# Сколько студентов в диапазоне 40-80
in_40_80 = np.sum((grades >= 40) & (grades <= 80))
print(f"В диапазоне 40-80: {in_40_80} из {len(grades)} студентов")

# sharey=True - одна шкала оси Y на всех трёх графиках
fig, axes = plt.subplots(1, 3, figsize=(15, 6), sharey=True)

# 1. Strip plot: все точки на одной вертикали, без смещения
axes[0].scatter(np.zeros(len(grades)), grades, color="#4C72B0",
                s=60, alpha=0.5)
axes[0].set_title("Strip plot (без смещения)")
axes[0].set_xlim(-0.5, 0.5)
axes[0].set_xticks([])

# 2. Jitter plot: случайное смещение по X в пределах ±0.2
jitter = np.random.uniform(-0.2, 0.2, len(grades))
axes[1].scatter(jitter, grades, color="#DD8452", s=60, alpha=0.7)
axes[1].set_title("Jitter plot (смещение ±0.2)")
axes[1].set_xlim(-0.5, 0.5)
axes[1].set_xticks([])

# 3. Dot plot со стекированием: бины шириной 20,
# точки одного бина выстраиваются в ряд одна за другой
bins = np.arange(0, 101, 20)
dot_x = []
dot_y = []
for k in range(len(bins) - 1):
    in_bin = grades[(grades >= bins[k]) & (grades < bins[k + 1])]
    bin_center = (bins[k] + bins[k + 1]) / 2
    for j in range(len(in_bin)):
        dot_x.append(j + 1)
        dot_y.append(bin_center)
axes[2].scatter(dot_x, dot_y, color="#55A868", s=90, edgecolor="black")
axes[2].set_title("Dot plot (стекирование, бин = 20)")
axes[2].set_xlabel("Число студентов в бине")
axes[2].set_xlim(0, 11)

# Линия медианы и общее оформление на каждом графике
for ax in axes:
    ax.axhline(median, color="red", linestyle="--", label=f"Медиана = {median:.0f}")
    ax.grid(axis="y", alpha=0.3)
    ax.legend(loc="upper right")

axes[0].set_ylabel("Оценка, баллы")
axes[0].set_ylim(0, 100)
fig.suptitle("Три варианта точечного графика: оценки 30 студентов")
plt.tight_layout()
plt.savefig("task_7-6_1.png", dpi=150)
plt.show()
