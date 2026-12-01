import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Данные: средние баллы двух групп по 7 предметам и полуширина 95% ДИ.
# Первые 6 предметов взяты из примера урока, информатика добавлена
df = pd.DataFrame({
    "Предмет": ["Математика", "Физика", "Химия", "История",
                "Биология", "Литература", "Информатика"],
    "Среднее A": [78, 65, 72, 88, 60, 74, 70],
    "Среднее B": [82, 70, 68, 75, 74, 69, 79],
    "ДИ A": [4, 5, 4, 3, 6, 5, 4],
    "ДИ B": [5, 4, 5, 4, 5, 4, 6],
})

# Сортировка по убыванию среднего балла группы A
df = df.sort_values("Среднее A", ascending=False)

# Разница B - A и её модуль
df["Разница B-A"] = df["Среднее B"] - df["Среднее A"]
df["Модуль разницы"] = abs(df["Разница B-A"])
print(df[["Предмет", "Среднее A", "Среднее B", "Разница B-A"]])
print()
print("Предметы по величине разрыва:")
print(df.sort_values("Модуль разницы", ascending=False)[["Предмет", "Модуль разницы"]])

y_pos = np.arange(len(df))

fig, ax = plt.subplots(figsize=(10, 6))

# Соединительные линии: зелёная, если B выше A, иначе серая
for y, mean_a, mean_b in zip(y_pos, df["Среднее A"], df["Среднее B"]):
    if mean_b > mean_a:
        ax.plot([mean_a, mean_b], [y, y], color="#2A9D8F", linewidth=4, zorder=1)
    else:
        ax.plot([mean_a, mean_b], [y, y], color="lightgray", linewidth=4, zorder=1)

# Точки со своими ДИ. Группу A чуть поднимаем, группу B чуть опускаем,
# чтобы отрезки ДИ не закрывали друг друга
ax.errorbar(df["Среднее A"], y_pos - 0.12, xerr=df["ДИ A"], fmt="o",
            color="#4C72B0", markersize=9, capsize=4, label="Группа A (±95% ДИ)")
ax.errorbar(df["Среднее B"], y_pos + 0.12, xerr=df["ДИ B"], fmt="o",
            color="#DD8452", markersize=9, capsize=4, label="Группа B (±95% ДИ)")

# Пустые линии нужны только для легенды цветов соединения
ax.plot([], [], color="#2A9D8F", linewidth=4, label="B выше A")
ax.plot([], [], color="lightgray", linewidth=4, label="A выше B")

# Оформление: предмет с самым высоким баллом A сверху, легенда под графиком
ax.set_yticks(y_pos)
ax.set_yticklabels(df["Предмет"])
ax.invert_yaxis()
ax.set_xlabel("Средний балл")
ax.set_title("Cleveland dot plot: успеваемость двух групп по 7 предметам")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=4)
ax.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.savefig("task_7-6_2.png", dpi=150)
plt.show()
