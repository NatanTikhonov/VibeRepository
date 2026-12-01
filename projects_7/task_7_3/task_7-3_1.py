import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Данные из условия: сколько студентов выбрали каждый факультатив
df = pd.DataFrame({
    "Предмет": ["Математика", "Физика", "Химия", "Биология", "История", "Литература"],
    "Студентов": [18, 12, 9, 15, 7, 11],
})

# Сортируем по убыванию перед построением
df = df.sort_values("Студентов", ascending=False)
print(df)

# Самый популярный и самый непопулярный предмет
max_count = df["Студентов"].max()
min_count = df["Студентов"].min()
print("Самый популярный:", df["Предмет"].iloc[0], "-", max_count)
print("Самый непопулярный:", df["Предмет"].iloc[-1], "-", min_count)

# Цвет столбца: зелёный для максимума, красный для минимума, остальные синие
colors = []
for count in df["Студентов"]:
    if count == max_count:
        colors.append("#2A9D8F")
    elif count == min_count:
        colors.append("#E63946")
    else:
        colors.append("#8DA0CB")

# Вертикальный bar plot
plt.figure(figsize=(9, 5))
bars = plt.bar(df["Предмет"], df["Студентов"], color=colors, edgecolor="black")

# Подписи значений над столбцами
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 0.3, str(int(height)),
             ha="center", va="bottom", fontsize=11, fontweight="bold")

# Легенда для выделенных цветов
max_patch = mpatches.Patch(color="#2A9D8F", label="Самый популярный")
min_patch = mpatches.Patch(color="#E63946", label="Самый непопулярный")
other_patch = mpatches.Patch(color="#8DA0CB", label="Остальные")
plt.legend(handles=[max_patch, min_patch, other_patch])

# Оформление
plt.title("Выбор факультативов студентами")
plt.xlabel("Предмет")
plt.ylabel("Количество студентов")
plt.ylim(0, max_count + 3)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("task_7-3_1.png", dpi=150)
plt.show()
