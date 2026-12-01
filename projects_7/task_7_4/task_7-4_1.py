import numpy as np
import matplotlib.pyplot as plt

# Данные из примера урока: оценки 30 студентов,
# каждая оценка заменена серединой своего интервала
grades = np.array([10]*2 + [30]*5 + [50]*10 + [70]*9 + [90]*4)

# Квартили и межквартильный размах
q1 = np.percentile(grades, 25)
median = np.percentile(grades, 50)
q3 = np.percentile(grades, 75)
iqr = q3 - q1

# Границы усов по правилу 1.5 * IQR
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

# Выбросы: всё, что за границами
outliers = grades[(grades < lower_bound) | (grades > upper_bound)]

# Реальные концы усов: крайние значения внутри границ
inside = grades[(grades >= lower_bound) & (grades <= upper_bound)]

print("Q1 =", q1)
print("Медиана =", median)
print("Q3 =", q3)
print("IQR =", iqr)
print("Нижняя граница усов =", lower_bound)
print("Верхняя граница усов =", upper_bound)
print("Концы усов на графике:", inside.min(), "и", inside.max())
print("Выбросы:", outliers, "- всего", len(outliers))

# Boxplot с заливкой ящика (patch_artist=True, цвет через boxprops)
plt.figure(figsize=(8, 6))
plt.boxplot(grades, patch_artist=True, widths=0.4,
            boxprops=dict(facecolor="#A6CEE3", edgecolor="#1F4E79"),
            medianprops=dict(color="#E63946", linewidth=2),
            flierprops=dict(marker="o", markerfacecolor="#E63946", markersize=8))

# Пунктирные линии Q1, медианы и Q3 с подписями.
# Q1 подписываем под линией, медиану и Q3 над линией,
# чтобы подписи не налезали, если значения совпадают
plt.axhline(q1, color="orange", linestyle="--")
plt.text(1.27, q1 - 1, f"Q1 = {q1:.0f}", color="orange", va="top", fontsize=11)
plt.axhline(median, color="green", linestyle="--")
plt.text(1.27, median + 1, f"Медиана = {median:.0f}", color="green", va="bottom", fontsize=11)
plt.axhline(q3, color="purple", linestyle="--")
plt.text(1.27, q3 + 1, f"Q3 = {q3:.0f}", color="purple", va="bottom", fontsize=11)

# Расчёт в рамке слева
calc_text = (f"IQR = {q3:.0f} - {q1:.0f} = {iqr:.0f}\n"
             f"Нижняя граница = {lower_bound:.0f}\n"
             f"Верхняя граница = {upper_bound:.0f}\n"
             f"Выбросов: {len(outliers)} (оценка {outliers[0]:.0f})")
plt.text(0.55, 97, calc_text, va="top", fontsize=10,
         bbox=dict(boxstyle="round", facecolor="white", edgecolor="gray"))

# Оформление
plt.title("Boxplot: оценки 30 студентов")
plt.ylabel("Оценка, баллы")
plt.xticks([1], ["Все студенты"])
plt.xlim(0.5, 1.6)
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("task_7-4_1.png", dpi=150)
plt.show()
