import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Данные: оценки 60 студентов (от 0 до 100 баллов).
# Структура как в примере урока, только каждая частота увеличена в 2 раза,
# чтобы наблюдений было не меньше 50.
np.random.seed(42)
grades = np.concatenate([
    np.random.uniform(0, 20, 4),
    np.random.uniform(20, 40, 10),
    np.random.uniform(40, 60, 20),
    np.random.uniform(60, 80, 18),
    np.random.uniform(80, 100, 8),
])

# Основные статистики
mean_value = np.mean(grades)
median_value = np.median(grades)
std_value = np.std(grades, ddof=1)  # выборочное стандартное отклонение

print("Число наблюдений:", len(grades))
print(f"Среднее: {mean_value:.2f}")
print(f"Медиана: {median_value:.2f}")
print(f"Стандартное отклонение: {std_value:.2f}")

# Density plot с заливкой (fill=True).
# bw_adjust = 0.8: при 0.5 кривая получается зубчатой,
# при 1.5 сглаживаются все детали
plt.figure(figsize=(9, 5))
sns.kdeplot(grades, fill=True, bw_adjust=0.8, color="#4C72B0",
            alpha=0.4, label="KDE (bw_adjust = 0.8)")

# Вертикальные линии среднего и медианы
plt.axvline(mean_value, color="red", linestyle="--", linewidth=2,
            label=f"Среднее = {mean_value:.1f}")
plt.axvline(median_value, color="green", linestyle="-.", linewidth=2,
            label=f"Медиана = {median_value:.1f}")

# Аннотация со статистиками в левом верхнем углу
stats_text = (f"n = {len(grades)}\n"
              f"mean = {mean_value:.1f}\n"
              f"median = {median_value:.1f}\n"
              f"std = {std_value:.1f}")
plt.text(0.02, 0.95, stats_text, transform=plt.gca().transAxes,
         va="top", fontsize=10,
         bbox=dict(boxstyle="round", facecolor="white", edgecolor="gray"))

# Оформление
plt.title("Плотность распределения оценок 60 студентов")
plt.xlabel("Оценка, баллы")
plt.ylabel("Плотность")
plt.legend(loc="upper right")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("task_7-1_1.png", dpi=150)
plt.show()
