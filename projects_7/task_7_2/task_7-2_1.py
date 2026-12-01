import numpy as np
import matplotlib.pyplot as plt

# Данные из примера урока: оценки 30 студентов,
# каждая оценка заменена серединой своего интервала
grades = np.array([10]*2 + [30]*5 + [50]*10 + [70]*9 + [90]*4)
n = len(grades)

# ECDF вручную: сортируем оценки, i-му значению даём долю i/n
sorted_grades = np.sort(grades)
cdf_values = np.arange(1, n + 1) / n

# Оценки, на которых F(x) достигает 0.25, 0.5 и 0.75
q1 = np.percentile(grades, 25)
median = np.percentile(grades, 50)
q3 = np.percentile(grades, 75)
print("Q1 =", q1)
print("Медиана =", median)
print("Q3 =", q3)

# Сколько студентов получили меньше 60 баллов
below_60 = np.sum(grades < 60)
percent_below_60 = below_60 / n * 100
print(f"Ниже 60 баллов: {below_60} из {n} студентов ({percent_below_60:.1f}%)")

# Ступенчатый график ECDF и точки наблюдений
plt.figure(figsize=(9, 6))
plt.step(sorted_grades, cdf_values, where="post", color="#4C72B0",
         linewidth=2.5, label="Эмпирический CDF")
plt.scatter(sorted_grades, cdf_values, color="#4C72B0", s=30, zorder=3)

# Горизонтальные линии на уровнях 0.25, 0.5, 0.75
# и вертикальные линии вниз к соответствующим оценкам
levels = [0.25, 0.5, 0.75]
values = [q1, median, q3]
names = ["Q1", "медиана", "Q3"]
colors = ["orange", "green", "purple"]
for i in range(3):
    plt.hlines(levels[i], 0, values[i], colors=colors[i], linestyles="--",
               label=f"F(x) = {levels[i]}: {names[i]} = {values[i]:.0f}")
    plt.vlines(values[i], 0, levels[i], colors=colors[i], linestyles="--")

# Отметка 60 баллов для ответа на вопрос
plt.axvline(60, color="gray", linestyle=":",
            label=f"60 баллов: ниже {percent_below_60:.1f}% студентов")

# Оформление
plt.title("Эмпирический CDF: оценки 30 студентов")
plt.xlabel("Оценка, баллы")
plt.ylabel("Накопленная доля F(x)")
plt.xlim(0, 100)
plt.ylim(0, 1.05)
plt.legend(loc="upper left")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("task_7-2_1.png", dpi=150)
plt.show()
