import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Данные: 80 студентов, генерация как в примере урока (seed = 55)
np.random.seed(55)
n = 80
study = np.random.uniform(2, 10, n)
score = np.clip(study * 7 + np.random.normal(30, 8, n), 0, 100)
sleep = np.clip(-study * 0.5 + np.random.normal(8, 1, n), 4, 10)

variables = [study, score, sleep]
names = ["Часы учёбы", "Оценка", "Часы сна"]

fig, axes = plt.subplots(3, 3, figsize=(12, 11))

for i in range(3):
    for j in range(3):
        ax = axes[i][j]

        if i == j:
            # Диагональ: гистограмма переменной
            ax.hist(variables[i], bins=14, color="gray", edgecolor="white")
            ax.set_title(names[i], fontsize=11, fontweight="bold")
        else:
            # Вне диагонали: по X переменная столбца, по Y переменная строки
            x = variables[j]
            y = variables[i]
            slope, intercept, r, p, se = stats.linregress(x, y)

            # Сильная связь (|r| > 0.6) - красный цвет, остальные - синий
            if abs(r) > 0.6:
                color = "#E63946"
            else:
                color = "#4C72B0"

            ax.scatter(x, y, color=color, alpha=0.5, s=25)
            x_line = np.linspace(x.min(), x.max(), 100)
            ax.plot(x_line, slope * x_line + intercept, color="black",
                    linestyle="--", linewidth=1.5)
            # Подпись r ставим в верхний угол, где нет точек:
            # при r > 0 точки идут вверх вправо, поэтому слева, иначе справа
            if r > 0:
                text_x = 0.05
                text_align = "left"
            else:
                text_x = 0.95
                text_align = "right"
            ax.text(text_x, 0.93, f"r = {r:.2f}", transform=ax.transAxes,
                    ha=text_align, va="top", fontsize=10, fontweight="bold", color=color,
                    bbox=dict(boxstyle="round", facecolor="white", edgecolor=color))

            # Каждую пару печатаем один раз (верхний треугольник матрицы)
            if j > i:
                print(f"{names[i]} - {names[j]}: r = {r:.2f}")

        # Подписи осей только у крайних графиков
        if j == 0:
            ax.set_ylabel(names[i])
        if i == 2:
            ax.set_xlabel(names[j])
        ax.grid(alpha=0.3)

fig.suptitle("Scatter matrix: часы учёбы, оценка, часы сна (n = 80)\n"
             "красным выделены пары с |r| > 0.6", fontsize=13)
plt.tight_layout()
plt.savefig("task_7-7_2.png", dpi=150)
plt.show()
